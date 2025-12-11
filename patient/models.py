# patient/models.py
from django.db import models
from django.conf import settings
import re

GENDER_CHOICES = [
    ("M", "Male"),
    ("F", "Female"),
    ("O", "Other"),
]

BLOOD_GROUPS = [
    ("A+", "A+"), ("A-", "A-"),
    ("B+", "B+"), ("B-", "B-"),
    ("AB+", "AB+"), ("AB-", "AB-"),
    ("O+", "O+"), ("O-", "O-"),
]


def next_patient_code():
    """
    Auto-generate PAT001, PAT002 ...
    """
    last = Patient.objects.all().order_by("id").last()
    if not last or not getattr(last, "patient_id", None):
        return "PAT001"

    m = re.match(r"PAT(\d+)", last.patient_id)
    if m:
        num = int(m.group(1)) + 1
        return "PAT" + str(num).zfill(3)

    return "PAT" + str(Patient.objects.count() + 1).zfill(3)


class Patient(models.Model):
    # link to logged-in user (role = "patient")
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="patient_profile",
    )

    patient_id = models.CharField(
        max_length=10,
        unique=True,
        default=next_patient_code,
    )

    name = models.CharField(max_length=200)
    birthdate = models.DateField(null=True, blank=True)
    gender = models.CharField(
        max_length=1,
        choices=GENDER_CHOICES,
        default="M",
    )
    blood_group = models.CharField(
        max_length=3,
        choices=BLOOD_GROUPS,
        null=True,
        blank=True,
    )
    address = models.TextField(blank=True)
    contact_number = models.CharField(max_length=20, blank=True)
    emergency_contact = models.CharField(max_length=20, blank=True)
    married = models.BooleanField(default=False)
    children_count = models.PositiveIntegerField(null=True, blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient_id} - {self.name}"


class MedicalHistory(models.Model):
    patient = models.ForeignKey(
        Patient,
        on_delete=models.CASCADE,
        related_name="histories",
    )
    date = models.DateField()
    bp = models.CharField(max_length=50, blank=True)       # e.g. 120/80
    sugar = models.CharField(max_length=50, blank=True)    # e.g. fasting / PP
    notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-created_at"]

    def __str__(self):
        return f"History {self.date} for {self.patient.patient_id}"
