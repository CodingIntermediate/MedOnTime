from django.contrib import admin
from .models import (
    PatientProfile,
    Medicine,
    BodyCategory,
    MedicineRecord,
    MedicineSchedule,
    MedicineIntakeLog
)

admin.site.register(PatientProfile)
admin.site.register(Medicine)
admin.site.register(BodyCategory)
admin.site.register(MedicineRecord)
admin.site.register(MedicineSchedule)
admin.site.register(MedicineIntakeLog)