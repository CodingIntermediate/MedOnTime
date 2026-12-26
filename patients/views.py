from datetime import datetime, timedelta
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.db.models import Q, Prefetch
from django.views.decorators.http import require_POST
from django.http import HttpResponseBadRequest
from django.contrib import messages

from .forms import PatientRegistrationForm, PatientProfileForm
from .models import (
    PatientProfile,
    MedicineRecord,
    MedicineSchedule,
    MedicineIntakeLog,
    BodyCategory,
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


def register_patient(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = PatientRegistrationForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            full_name = form.cleaned_data['full_name']
            phone = form.cleaned_data['phone']

            user = User.objects.create_user(username=username, password=password)

            existing_profile = PatientProfile.objects.filter(phone=phone).first()

            if existing_profile:
                existing_profile.user = user
                existing_profile.full_name = full_name
                existing_profile.save()
            else:
                PatientProfile.objects.create(
                    user=user,
                    full_name=full_name,
                    phone=phone
                )

            login(request, user)
            return redirect('dashboard')
    else:
        form = PatientRegistrationForm()

    return render(request, 'patients/register.html', {'form': form})


def patient_login(request):
    if request.user.is_authenticated:
        if hasattr(request.user, 'pharmacy_profile'):
            return redirect('pharmacy_dispense')
        return redirect('dashboard')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            if hasattr(user, 'patientprofile'):
                login(request, user)
                return redirect('dashboard')
            elif hasattr(user, 'pharmacy_profile'):
                login(request, user)
                return redirect('pharmacy_dispense')
            else:
                login(request, user)
                return redirect('dashboard')
        else:
            return render(request, 'patients/login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'patients/login.html')


def patient_logout(request):
    logout(request)
    return redirect('home')


@login_required(login_url='patient_login')
def dashboard(request):
    # If a pharmacy user navigates here, redirect to pharmacy desk
    if hasattr(request.user, 'pharmacy_profile'):
        return redirect('pharmacy_dispense')

    # Guard: verify user has a patient profile
    try:
        patient = request.user.patientprofile
    except (PatientProfile.DoesNotExist, AttributeError):
        messages.error(request, "Patient profile not found for this account.")
        return redirect('patient_login')

    today = timezone.localdate()

    # Active medicine records for today
    today_records = MedicineRecord.objects.filter(
        patient=patient,
        start_date__lte=today,
        end_date__gte=today
    )

    # Schedules for today's active medicines
    today_schedules = MedicineSchedule.objects.filter(
        medicine_record__in=today_records
    ).select_related('medicine_record', 'medicine_record__medicine').order_by('intake_time')

    today_medicines = []
    reminders = []

    for sched in today_schedules:
        log = MedicineIntakeLog.objects.filter(
            schedule=sched,
            scheduled_date=today
        ).first()

        status = log.status if log else 'pending'

        # If pending, add to reminders list
        if status == 'pending':
            reminders.append({
                'schedule': sched,
                'message': f"Time to take {sched.medicine_record.medicine.name} ({sched.medicine_record.dosage})"
            })

        # Safely determine dose timing label in Python
        intake_hour = sched.intake_time.hour if sched.intake_time else 8
        if intake_hour < 12:
            dose_label = '🌅 Morning Dose'
            dose_color = 'amber'
        elif intake_hour < 17:
            dose_label = '☀️ Afternoon Dose'
            dose_color = 'blue'
        else:
            dose_label = '🌙 Night Dose'
            dose_color = 'indigo'

        today_medicines.append({
            'schedule': sched,
            'status': status,
            'dose_label': dose_label,
            'dose_color': dose_color,
        })

    # Categories for this patient
    categories = BodyCategory.objects.filter(
        medicinerecord__patient=patient
    ).distinct()

    context = {
        'patient': patient,
        'today': today,
        'today_medicines': today_medicines,
        'reminders': reminders,
        'categories': categories,
    }
    return render(request, 'patients/dashboard.html', context)


@login_required
def medicine_details(request, record_id):
    patient = get_object_or_404(PatientProfile, user=request.user)
    medicine_record = get_object_or_404(
        MedicineRecord.objects.select_related('doctor', 'pharmacy', 'medicine', 'category'),
        id=record_id,
        patient=patient
    )
    schedules = medicine_record.schedules.all().order_by('intake_time')

    return render(request, 'patients/medicine_details.html', {
        'medicine_record': medicine_record,
        'schedules': schedules,
    })


@login_required
def category_list(request):
    patient = get_object_or_404(PatientProfile, user=request.user)
    categories = BodyCategory.objects.filter(
        medicinerecord__patient=patient
    ).distinct().order_by('name')

    return render(request, 'patients/category_list.html', {
        'categories': categories
    })


@login_required
def category_details(request, category_id):
    patient = get_object_or_404(PatientProfile, user=request.user)
    category = get_object_or_404(BodyCategory, id=category_id)
    medicines = MedicineRecord.objects.filter(
        patient=patient,
        category=category
    ).select_related('medicine', 'category')

    return render(request, 'patients/category_details.html', {
        'category': category,
        'medicines': medicines,
        'medicine_records': medicines,
    })


@login_required
@require_POST
def update_intake_status(request, schedule_id):
    patient = get_object_or_404(PatientProfile, user=request.user)
    schedule = get_object_or_404(
        MedicineSchedule,
        id=schedule_id,
        medicine_record__patient=patient
    )
    status = request.POST.get('status')
    valid_statuses = dict(MedicineIntakeLog.STATUS_CHOICES)

    if status not in valid_statuses:
        return HttpResponseBadRequest("Invalid status")

    today = timezone.localdate()

    log, created = MedicineIntakeLog.objects.get_or_create(
        schedule=schedule,
        scheduled_date=today,
        defaults={
            'status': status,
            'taken_at': timezone.now() if status == 'taken' else None
        }
    )

    if not created:
        log.status = status
        log.taken_at = timezone.now() if status == 'taken' else None
        log.save()

    return redirect('dashboard')


@login_required
def medicine_history(request):
    patient = get_object_or_404(PatientProfile, user=request.user)
    history = MedicineIntakeLog.objects.filter(
        schedule__medicine_record__patient=patient
    ).select_related(
        'schedule__medicine_record__medicine',
        'schedule__medicine_record__category'
    ).order_by('-scheduled_date', '-schedule__intake_time')

    return render(request, 'patients/medicine_history.html', {
        'history': history
    })


@login_required
def patient_profile(request):
    patient = get_object_or_404(PatientProfile, user=request.user)

    if request.method == 'POST':
        form = PatientProfileForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect('patient_profile')
    else:
        form = PatientProfileForm(instance=patient)

    return render(request, 'patients/patient_profile.html', {
        'patient': patient,
        'form': form
    })


# ==========================================
# CUSTOM ERROR HANDLERS
# ==========================================

def custom_404(request, exception=None):
    return render(request, '404.html', status=404)


def custom_500(request):
    return render(request, '500.html', status=500)


def custom_403(request, exception=None):
    return render(request, '403.html', status=403)


def custom_400(request, exception=None):
    return render(request, '400.html', status=400)