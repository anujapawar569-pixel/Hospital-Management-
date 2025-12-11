# doctor/models.py
from django.db import models
from django.conf import settings


class Doctor(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name="doctor_profile"
    )

    full_name = models.CharField(max_length=200)
    qualification = models.CharField(max_length=200, blank=True)       # NEW
    specialization = models.CharField(max_length=200, blank=True)
    experience_years = models.PositiveIntegerField(default=0)
    working_time = models.CharField(max_length=200, blank=True)        # NEW

    phone = models.CharField(max_length=20, blank=True)
    clinic_name = models.CharField(max_length=200, blank=True)
    address = models.TextField(blank=True)

    def __str__(self):
        return self.full_name
