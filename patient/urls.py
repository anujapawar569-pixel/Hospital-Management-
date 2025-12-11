# patient/urls.py

from django.urls import path
from . import views

app_name = "patient"

urlpatterns = [
    # Patient panel
    path("dashboard/", views.patient_dashboard, name="dashboard"),
    path("create/", views.patient_create, name="create"),
    path("update/", views.patient_update, name="update"),
    path("history/", views.patient_history, name="history"),
    path("doctors/", views.patient_doctors_list, name="doctors"),

    # Doctor side
    path("doctor/patients/", views.doctor_patient_list, name="doctor_patient_list"),
    path(
        "doctor/patients/<int:patient_id>/history/",
        views.doctor_patient_history,
        name="doctor_patient_history",
    ),
    path(
        "doctor/patients/<int:patient_id>/history/<int:history_id>/edit/",
        views.doctor_edit_history,
        name="doctor_edit_history",
    ),
    path(
        "doctor/patients/<int:patient_id>/history/<int:history_id>/delete/",
        views.doctor_delete_history,
        name="doctor_delete_history",
    ),
]
