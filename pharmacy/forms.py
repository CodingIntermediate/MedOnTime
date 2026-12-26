from django import forms
from django.contrib.auth.models import User
from .models import PharmacyProfile

# Step 1: Quick Register (Only 3 essential fields)
class PharmacyQuickRegisterForm(forms.ModelForm):
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': '••••••••', 'class': 'form-input'})
    )
    confirm_password = forms.CharField(
        widget=forms.PasswordInput(attrs={'placeholder': '••••••••', 'class': 'form-input'})
    )

    class Meta:
        model = PharmacyProfile
        fields = ['store_name', 'phone']

    def clean_phone(self):
        phone = self.cleaned_data.get('phone')
        if PharmacyProfile.objects.filter(phone=phone).exists():
            raise forms.ValidationError("A pharmacy with this mobile number already exists.")
        if User.objects.filter(username=phone).exists():
            raise forms.ValidationError("This mobile number is already in use.")
        return phone

    def clean(self):
        cleaned_data = super().clean()
        password = cleaned_data.get("password")
        confirm_password = cleaned_data.get("confirm_password")

        if password and confirm_password and password != confirm_password:
            self.add_error('confirm_password', "Passwords do not match.")
        return cleaned_data


# Step 2: Complete Profile Mandatory Form
class CompleteProfileForm(forms.ModelForm):
    class Meta:
        model = PharmacyProfile
        fields = [
            'manager_name', 'owner_name', 'service_number', 
            'place', 'address', 'location_address'
        ]
        widgets = {
            'manager_name': forms.TextInput(attrs={'required': True}),
            'owner_name': forms.TextInput(attrs={'required': True}),
            'service_number': forms.TextInput(attrs={'required': True}),
            'place': forms.TextInput(attrs={'required': True}),
            'address': forms.Textarea(attrs={'rows': 2, 'required': True}),
            'location_address': forms.TextInput(attrs={'placeholder': 'Landmark / Area'}),
        }


# Step 3: Profile Edit Form (For settings page)
class PharmacyProfileUpdateForm(forms.ModelForm):
    class Meta:
        model = PharmacyProfile
        fields = [
            'store_name', 'phone', 'manager_name', 
            'owner_name', 'service_number', 'place', 
            'address', 'location_address'
        ]