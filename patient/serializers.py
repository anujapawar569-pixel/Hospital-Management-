# patient/serializers.py

from rest_framework import serializers
from .models import Patient, MedicalHistory
from doctor.models import Doctor   # जर Patient मध्ये doctor FK असेल तर

class MedicalHistorySerializer(serializers.ModelSerializer):
    class Meta:
        model = MedicalHistory
        fields = (
            "id",
            "date",
            "bp",
            "sugar",
            "notes",
            "created_at",
        )
        read_only_fields = ("id", "created_at")


class PatientSerializer(serializers.ModelSerializer):
    # reverse relation: Patient -> MedicalHistory (related_name="histories")
    histories = MedicalHistorySerializer(many=True, read_only=True)

    # जर Patient model मध्ये `doctor = ForeignKey(Doctor, ...)` असेल तर:
    # doctor id ने set करायला field (optional)
    doctor = serializers.PrimaryKeyRelatedField(
        queryset=Doctor.objects.all(),
        required=False,
        allow_null=True,
    )

    class Meta:
        model = Patient
        fields = (
            "id",
            "patient_id",
            "name",
            "birthdate",
            "gender",
            "blood_group",
            "address",
            "contact_number",
            "emergency_contact",
            "married",
            "children_count",
            "created_at",
            "doctor",      # <-- डॉक्टरची PK (id)
            "histories",   # <-- nested medical history list
        )
        read_only_fields = ("id", "patient_id", "created_at")
