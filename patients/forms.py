from django import forms
from django.contrib.auth.models import User
from .models import PatientProfile


class PatientRegistrationForm(forms.Form):

    full_name = forms.CharField(max_length=100)

    username = forms.CharField(max_length=150)

    phone = forms.CharField(max_length=15)

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    confirm_password = forms.CharField(
        widget=forms.PasswordInput
    )

    def clean_username(self):
        username = self.cleaned_data['username']

        if User.objects.filter(username=username).exists():
            raise forms.ValidationError("Username already exists")

        return username

    
    def clean_phone(self):

        phone = self.cleaned_data['phone'].strip()

        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        if PatientProfile.objects.filter(phone=phone).exists():
            raise forms.ValidationError(
                "Phone number already exists."
            )

        return phone

    def clean(self):
        cleaned_data = super().clean()

        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password and confirm_password:
            if password != confirm_password:
                raise forms.ValidationError("Passwords do not match")

        return cleaned_data
    

class PatientProfileForm(forms.ModelForm):

    class Meta:
        model = PatientProfile

        fields = [
            'full_name',
            'phone',
            'date_of_birth'
        ]

        widgets = {
            'date_of_birth': forms.DateInput(
                attrs={'type': 'date'}
            ),
            'phone': forms.TextInput(attrs={
                'inputmode': 'numeric',
                'maxlength': '10',
                'pattern': '[0-9]{10}',
                'placeholder': 'My 10 digit phone number..'
            })
        }

    def clean_phone(self):

        phone = self.cleaned_data['phone'].strip()

        # Check numbers only and exactly 10 digits
        if not phone.isdigit() or len(phone) != 10:
            raise forms.ValidationError(
                "Phone number must contain exactly 10 digits."
            )

        # Check duplicate phone numbers
        if PatientProfile.objects.filter(
            phone=phone
        ).exclude(
            pk=self.instance.pk
        ).exists():

            raise forms.ValidationError(
                "This phone number is already registered."
            )

        return phone