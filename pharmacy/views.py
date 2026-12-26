import re
from datetime import datetime, time, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import JsonResponse
from django.utils import timezone
from django.db import transaction

from .models import PharmacyProfile, Doctor, DispenseHistory
from .forms import (
    PharmacyQuickRegisterForm, 
    CompleteProfileForm, 
    PharmacyProfileUpdateForm
)
from patients.models import (
    PatientProfile, 
    Medicine, 
    BodyCategory, 
    MedicineRecord, 
    MedicineSchedule
)


def landing_page(request):
    """Serves the main landing page at root http://127.0.0.1:8000/"""
    user_type = None
    if request.user.is_authenticated:
        if hasattr(request.user, 'pharmacy_profile'):
            user_type = 'pharmacy'
        elif hasattr(request.user, 'patientprofile'):
            user_type = 'patient'

    return render(request, 'index.html', {
        'user_type': user_type
    })


def pharmacy_register(request):
    """Step 1: Quick Register (Store Name, Phone, Password)"""
    if request.user.is_authenticated and hasattr(request.user, 'pharmacy_profile'):
        if not request.user.pharmacy_profile.is_profile_complete:
            return redirect('pharmacy_complete_profile')
        return redirect('pharmacy_dispense')

    if request.method == 'POST':
        form = PharmacyQuickRegisterForm(request.POST)
        if form.is_valid():
            with transaction.atomic():
                phone = form.cleaned_data['phone']
                password = form.cleaned_data['password']

                user = User.objects.create_user(
                    username=phone,
                    password=password
                )

                pharmacy = form.save(commit=False)
                pharmacy.user = user
                pharmacy.is_profile_complete = False
                pharmacy.save()

                login(request, user)
                messages.info(request, "Account created! Please complete your store profile to continue.")
                return redirect('pharmacy_complete_profile')
    else:
        form = PharmacyQuickRegisterForm()

    return render(request, 'pharmacy/register.html', {'form': form})


@login_required
def pharmacy_complete_profile(request):
    """Step 2: Mandatory Profile Completion before accessing Desk"""
    pharmacy = get_object_or_404(PharmacyProfile, user=request.user)

    if pharmacy.is_profile_complete:
        return redirect('pharmacy_dispense')

    if request.method == 'POST':
        form = CompleteProfileForm(request.POST, instance=pharmacy)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.is_profile_complete = True
            profile.save()
            messages.success(request, f"Profile completed! Welcome to MedOnT, {pharmacy.store_name}.")
            return redirect('pharmacy_dispense')
    else:
        form = CompleteProfileForm(instance=pharmacy)

    return render(request, 'pharmacy/complete_profile.html', {
        'form': form,
        'pharmacy': pharmacy
    })


def pharmacy_login(request):
    if request.user.is_authenticated and hasattr(request.user, 'pharmacy_profile'):
        if not request.user.pharmacy_profile.is_profile_complete:
            return redirect('pharmacy_complete_profile')
        return redirect('pharmacy_dispense')

    if request.method == 'POST':
        phone = request.POST.get('phone', '').strip()
        password = request.POST.get('password', '')

        user = authenticate(request, username=phone, password=password)

        if user is not None:
            if hasattr(user, 'pharmacy_profile'):
                login(request, user)
                if not user.pharmacy_profile.is_profile_complete:
                    return redirect('pharmacy_complete_profile')
                return redirect('pharmacy_dispense')
            else:
                messages.error(request, "This account is not registered as a Pharmacy.")
        else:
            messages.error(request, "Invalid mobile number or password.")

    return render(request, 'pharmacy/login.html')


@login_required
def pharmacy_logout(request):
    logout(request)
    return redirect('home')


@login_required
def ajax_patient_lookup(request):
    phone = request.GET.get('phone', '').strip()
    if phone:
        patient = PatientProfile.objects.filter(phone=phone).first()
        if patient:
            return JsonResponse({'exists': True, 'name': patient.full_name})
    return JsonResponse({'exists': False, 'name': ''})


def parse_time_patterns(time_str):
    time_str = time_str.strip().lower()
    times = []

    # 1-0-1 pattern
    pattern_match = re.match(r'^([0-9])-([0-9])-([0-9])$', time_str)
    if pattern_match:
        m, a, n = pattern_match.groups()
        if int(m) > 0:
            times.append(time(8, 0))   # 8:00 AM
        if int(a) > 0:
            times.append(time(13, 0))  # 1:00 PM
        if int(n) > 0:
            times.append(time(20, 0))  # 8:00 PM
        return times

    if 'morning' in time_str or 'mrng' in time_str:
        times.append(time(8, 0))
    if 'afternoon' in time_str or 'noon' in time_str:
        times.append(time(13, 0))
    if 'evening' in time_str or 'night' in time_str:
        times.append(time(20, 0))

    if not times:
        for fmt in ('%H:%M', '%I:%M %p', '%I:%M%p', '%H:%M:%S'):
            try:
                dt = datetime.strptime(time_str, fmt)
                times.append(dt.time())
                break
            except ValueError:
                pass

    if not times:
        times.append(time(9, 0))

    return times


def parse_period_to_days(period_str):
    period_str = period_str.strip().lower()
    match = re.search(r'(\d+)', period_str)
    num = int(match.group(1)) if match else 7

    if 'month' in period_str:
        return num * 30
    elif 'week' in period_str:
        return num * 7
    elif 'year' in period_str:
        return num * 365
    return num


@login_required
def pharmacy_dispense(request):
    pharmacy = get_object_or_404(PharmacyProfile, user=request.user)

    # Force profile completion guard
    if not pharmacy.is_profile_complete:
        return redirect('pharmacy_complete_profile')

    if request.method == 'POST':
        patient_phone = request.POST.get('patient_phone', '').strip()
        patient_name = request.POST.get('patient_name', '').strip()
        doctor_name_input = request.POST.get('doctor_name', '').strip()

        medicine_names = request.POST.getlist('medicine_name[]')
        quantities = request.POST.getlist('quantity[]')
        times = request.POST.getlist('time[]')
        periods = request.POST.getlist('period[]')
        usages = request.POST.getlist('usage[]')

        if not patient_phone:
            messages.error(request, "Patient mobile number is required.")
            return redirect('pharmacy_dispense')

        with transaction.atomic():
            # 1. Patient Profile
            patient, _ = PatientProfile.objects.get_or_create(
                phone=patient_phone,
                defaults={'full_name': patient_name if patient_name else f"Patient {patient_phone[-4:]}"}
            )
            if patient_name and patient.full_name != patient_name:
                patient.full_name = patient_name
                patient.save()

            # 2. Doctor
            doctor = None
            if doctor_name_input:
                clean_doc_name = doctor_name_input.strip()
                doctor, _ = Doctor.objects.get_or_create(
                    name=clean_doc_name,
                    defaults={'pharmacy': pharmacy}
                )

            # 3. Add Medicines
            today = timezone.localdate()

            for i in range(len(medicine_names)):
                med_name = medicine_names[i].strip()
                if not med_name:
                    continue

                qty = quantities[i].strip() if i < len(quantities) else '1 dosage'
                time_val = times[i].strip() if i < len(times) else '1-0-1'
                period_val = periods[i].strip() if i < len(periods) else '5 days'
                usage_val = usages[i].strip() if i < len(usages) else 'General'

                category, _ = BodyCategory.objects.get_or_create(name=usage_val.capitalize())
                medicine_obj, _ = Medicine.objects.get_or_create(name=med_name)

                days = parse_period_to_days(period_val)
                end_date = today + timedelta(days=days)

                record = MedicineRecord.objects.create(
                    patient=patient,
                    medicine=medicine_obj,
                    category=category,
                    doctor=doctor,
                    pharmacy=pharmacy,
                    doctor_name=doctor.name if doctor else doctor_name_input,
                    pharmacy_name=pharmacy.store_name,
                    dosage=qty,
                    prescribed_date=today,
                    start_date=today,
                    end_date=end_date,
                    instructions=f"Period: {period_val} | Frequency: {time_val}"
                )

                intake_times = parse_time_patterns(time_val)
                for t in intake_times:
                    MedicineSchedule.objects.create(
                        medicine_record=record,
                        intake_time=t
                    )

            # 4. History Log
            DispenseHistory.objects.create(
                pharmacy=pharmacy,
                patient=patient,
                doctor=doctor
            )

            messages.success(request, f"Prescription saved for {patient.phone}!")
            return redirect('pharmacy_dispense')

    recent_history = DispenseHistory.objects.filter(pharmacy=pharmacy).select_related('patient', 'doctor')[:10]
    existing_doctors = Doctor.objects.filter(pharmacy=pharmacy).order_by('name')
    existing_categories = BodyCategory.objects.all().order_by('name')

    return render(request, 'pharmacy/dispense.html', {
        'pharmacy': pharmacy,
        'recent_history': recent_history,
        'doctors': existing_doctors,
        'categories': existing_categories,
        'today': timezone.localdate(),
    })


@login_required
def pharmacy_history(request):
    pharmacy = get_object_or_404(PharmacyProfile, user=request.user)
    if not pharmacy.is_profile_complete:
        return redirect('pharmacy_complete_profile')

    history = DispenseHistory.objects.filter(pharmacy=pharmacy).select_related('patient', 'doctor')

    return render(request, 'pharmacy/history.html', {
        'pharmacy': pharmacy,
        'history': history
    })


@login_required
def pharmacy_profile(request):
    pharmacy = get_object_or_404(PharmacyProfile, user=request.user)
    if not pharmacy.is_profile_complete:
        return redirect('pharmacy_complete_profile')

    if request.method == 'POST':
        form = PharmacyProfileUpdateForm(request.POST, instance=pharmacy)
        if form.is_valid():
            form.save()
            messages.success(request, "Store profile updated successfully.")
            return redirect('pharmacy_profile')
    else:
        form = PharmacyProfileUpdateForm(instance=pharmacy)

    return render(request, 'pharmacy/profile.html', {
        'pharmacy': pharmacy,
        'form': form
    })
    
    
    
def custom_404(request, exception):
    """When user enters wrong URL"""
    return render(request, '404.html', status=404)

def custom_500(request):
    """When server crashes"""
    return render(request, '500.html', status=500)

def custom_403(request, exception):
    """When user has no permission"""
    return render(request, '403.html', status=403)

def custom_400(request, exception):
    """When bad request is sent"""
    return render(request, '400.html', status=400)