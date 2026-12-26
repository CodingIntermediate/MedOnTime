from django.db import models
from django.contrib.auth.models import User
from patients.models import PatientProfile

class PharmacyProfile(models.Model):
    user = models.OneToOneField(
        User, 
        on_delete=models.CASCADE, 
        related_name='pharmacy_profile'
    )
    # Step 1: Quick Register Fields
    store_name = models.CharField(max_length=200, verbose_name="Pharmacy/Store Name")
    phone = models.CharField(max_length=15, unique=True, verbose_name="Mobile Number")
    
    # Step 2: Complete Profile Fields (blank initially)
    manager_name = models.CharField(max_length=150, blank=True, verbose_name="Manager/Staff Name")
    owner_name = models.CharField(max_length=150, blank=True, verbose_name="Owner Name")
    service_number = models.CharField(max_length=100, blank=True, verbose_name="Service / License Number")
    place = models.CharField(max_length=100, blank=True)
    address = models.TextField(blank=True, verbose_name="Store Address")
    location_address = models.TextField(blank=True, verbose_name="Location / Landmark Address")
    
    # Profile Completion Status
    is_profile_complete = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.store_name} ({self.phone})"


class Doctor(models.Model):
    name = models.CharField(max_length=150)
    specialization = models.CharField(max_length=150, blank=True, default="General Physician")
    phone = models.CharField(max_length=20, blank=True)
    pharmacy = models.ForeignKey(
        PharmacyProfile, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True, 
        related_name='added_doctors'
    )

    def __str__(self):
        return f"Dr. {self.name}" if not self.name.lower().startswith("dr.") else self.name


class DispenseHistory(models.Model):
    pharmacy = models.ForeignKey(
        PharmacyProfile, 
        on_delete=models.CASCADE, 
        related_name='dispense_logs'
    )
    patient = models.ForeignKey(
        PatientProfile, 
        on_delete=models.CASCADE, 
        related_name='pharmacy_visits'
    )
    doctor = models.ForeignKey(
        Doctor, 
        on_delete=models.SET_NULL, 
        null=True, 
        blank=True
    )
    dispensed_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-dispensed_at']

    def __str__(self):
        return f"{self.patient.phone} - {self.dispensed_at.strftime('%d-%b-%Y %I:%M %p')}"