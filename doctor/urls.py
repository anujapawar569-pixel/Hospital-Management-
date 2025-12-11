# doctor/urls.py

from django.urls import path
from .views import (
    doctor_dashboard,
    doctor_profile,
    doctor_list,
    doctor_create,
    doctor_update,
    doctor_delete,
)

app_name = "doctor"

urlpatterns = [
    path("dashboard/", doctor_dashboard, name="dashboard"),
    path("profile/", doctor_profile, name="profile"),
    path("list/", doctor_list, name="list"),
    path("create/", doctor_create, name="create"),
    path("update/<int:pk>/", doctor_update, name="update"),
    path("delete/<int:pk>/", doctor_delete, name="delete"),
]
