# doctor/forms.py

from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        # Auto include all fields from Doctor model
        fields = "__all__"
        # जर user field आपण code मध्ये set करणार असू (उदा. logged in user),
        # तर खालीलप्रमाणे exclude करू शकतेस:
        # exclude = ["user"]
# doctor/forms.py
from django import forms
from .models import Doctor


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = [
            "user",
            "full_name",
            "qualification",        # NEW
            "specialization",
            "experience_years",
            "working_time",         # NEW
            "phone",
            "clinic_name",
            "address",
        ]

