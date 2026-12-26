from django.db import models
from django.contrib.auth.models import User

class PatientProfile(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    full_name = models.CharField(max_length=100)
    phone = models.CharField(max_length=15, unique=True)
    date_of_birth = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.full_name} ({self.phone})"
    

class Medicine(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    

class BodyCategory(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name
    

class MedicineRecord(models.Model):
    patient = models.ForeignKey(
        PatientProfile,
        on_delete=models.CASCADE,
        related_name='medicines'
    )
    medicine = models.ForeignKey(
        Medicine,
        on_delete=models.PROTECT
    )
    category = models.ForeignKey(
        BodyCategory,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )

    # Relationships to Pharmacy module
    doctor = models.ForeignKey(
        'pharmacy.Doctor',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='prescribed_medicines'
    )
    pharmacy = models.ForeignKey(
        'pharmacy.PharmacyProfile',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='dispensed_medicines'
    )

    doctor_name = models.CharField(max_length=100, blank=True)
    pharmacy_name = models.CharField(max_length=150, blank=True)

    dosage = models.CharField(max_length=100)
    instructions = models.TextField(blank=True)

    prescribed_date = models.DateField()
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return f"{self.patient.full_name} - {self.medicine.name}"


class MedicineSchedule(models.Model):
    medicine_record = models.ForeignKey(
        MedicineRecord,
        on_delete=models.CASCADE,
        related_name='schedules'
    )
    intake_time = models.TimeField()

    def __str__(self):
        return f"{self.medicine_record.medicine.name} - {self.intake_time}"


class MedicineIntakeLog(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Pending'),
        ('taken', 'Taken'),
        ('skipped', 'Skipped'),
    ]

    schedule = models.ForeignKey(
        MedicineSchedule,
        on_delete=models.CASCADE,
        related_name='intake_logs'
    )
    scheduled_date = models.DateField()
    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='pending'
    )
    taken_at = models.DateTimeField(null=True, blank=True)
    
    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=['schedule', 'scheduled_date'],
                name='unique_daily_medicine_intake'
            )
        ]

    def __str__(self):
        return f"{self.schedule} - {self.status}"