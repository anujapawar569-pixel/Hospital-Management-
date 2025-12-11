# patient/admin.py
from django.contrib import admin
from .models import Patient, MedicalHistory


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("patient_id", "name", "gender", "birthdate", "contact_number", "married")
    search_fields = ("patient_id", "name", "contact_number")
    readonly_fields = ("patient_id", "created_at")


@admin.register(MedicalHistory)
class MedicalHistoryAdmin(admin.ModelAdmin):
    list_display = ("patient", "date", "bp", "sugar")
    search_fields = ("patient__patient_id", "patient__name")
    raw_id_fields = ("patient",)
