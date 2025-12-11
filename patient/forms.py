# patient/forms.py
from django import forms
from .models import Patient, MedicalHistory


class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = [
            "name",
            "birthdate",
            "gender",
            "blood_group",
            "address",
            "contact_number",
            "emergency_contact",
            "married",
            "children_count",
        ]
        widgets = {
            "birthdate": forms.DateInput(attrs={"type": "date"}),
        }


class MedicalHistoryForm(forms.ModelForm):
    class Meta:
        model = MedicalHistory
        fields = ["date", "bp", "sugar", "notes"]
        widgets = {
            "date": forms.DateInput(attrs={"type": "date"}),
        }
