# doctor/admin.py

from django.contrib import admin
from .models import Doctor


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ("id", "user")  # इथे तुला हवे ते fields टाक
    # created_at read-only करायचा असेल तर field model मध्ये असायलाच पाहिजे
    # आत्ता error टाळण्यासाठी readonly_fields काढून टाकतो
    # readonly_fields = ("created_at",)
