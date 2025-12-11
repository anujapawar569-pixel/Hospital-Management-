# patient/views.py
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from django.contrib import messages

from .models import Patient, MedicalHistory
from .forms import PatientForm, MedicalHistoryForm
from doctor.models import Doctor


# ===============================
# Patient Dashboard
# ===============================
@login_required
def patient_dashboard(request):
    if getattr(request.user, "role", None) != "patient":
        return HttpResponseForbidden("Only patients can access this page.")

    patient = Patient.objects.filter(user=request.user).first()
    if not patient:
        return redirect("patient:create")

    return render(request, "patient/dashboard.html", {"patient": patient})


# ===============================
# Create Patient Profile
# ===============================
@login_required
def patient_create(request):
    if getattr(request.user, "role", None) != "patient":
        return HttpResponseForbidden("Only patients can access this page.")

    if Patient.objects.filter(user=request.user).exists():
        return redirect("patient:dashboard")

    if request.method == "POST":
        form = PatientForm(request.POST)
        if form.is_valid():
            patient = form.save(commit=False)
            patient.user = request.user
            patient.save()
            messages.success(request, "Profile created successfully.")
            return redirect("patient:dashboard")
    else:
        form = PatientForm()

    return render(request, "patient/create.html", {"form": form})


# ===============================
# Update Own Patient Profile
# ===============================
@login_required
def patient_update(request):
    if getattr(request.user, "role", None) != "patient":
        return HttpResponseForbidden("Only patients can access this page.")

    patient = Patient.objects.filter(user=request.user).first()
    if not patient:
        return redirect("patient:create")

    if request.method == "POST":
        form = PatientForm(request.POST, instance=patient)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully.")
            return redirect("patient:dashboard")
    else:
        form = PatientForm(instance=patient)

    return render(request, "patient/update.html", {"form": form, "patient": patient})


# ===============================
# Patient -> Own History (view + optional add)
# ===============================
@login_required
def patient_history(request):
    if getattr(request.user, "role", None) != "patient":
        return HttpResponseForbidden("Only patients can access this page.")

    patient = Patient.objects.filter(user=request.user).first()
    if not patient:
        return redirect("patient:create")

    # optional: allow patient to add own records (uncomment if you want)
    if request.method == "POST":
        date = request.POST.get("date")
        bp = request.POST.get("bp")
        sugar = request.POST.get("sugar")
        notes = request.POST.get("notes", "")
        if date:
            MedicalHistory.objects.create(
                patient=patient,
                date=date,
                bp=bp or "",
                sugar=sugar or "",
                notes=notes,
            )
            messages.success(request, "Medical record added.")
            return redirect("patient:history")

    histories = patient.histories.all().order_by("-date", "-created_at")
    return render(request, "patient/history.html", {"patient": patient, "histories": histories})


# ===============================
# Patient -> Available Doctors
# ===============================
@login_required
def patient_doctors_list(request):
    if getattr(request.user, "role", None) != "patient":
        return HttpResponseForbidden("Only patients can access this page.")

    doctors = Doctor.objects.all().order_by("id")
    return render(request, "patient/doctors_list.html", {"doctors": doctors})


# ===============================
# Doctor side -> Patients List
# ===============================
@login_required
def doctor_patient_list(request):
    if getattr(request.user, "role", None) not in ["doctor", "admin"]:
        return HttpResponseForbidden("Only doctors/admin can see patient list.")

    patients = Patient.objects.all().order_by("id")
    return render(request, "patient/doctor_patient_list.html", {"patients": patients})


# ===============================
# Doctor side -> Patient History (list + add)
# ===============================
@login_required
def doctor_patient_history(request, patient_id):
    if getattr(request.user, "role", None) not in ["doctor", "admin"]:
        return HttpResponseForbidden("Only doctors/admin can access this page.")

    patient = get_object_or_404(Patient, pk=patient_id)
    histories = patient.histories.all().order_by("-date", "-created_at")

    if request.method == "POST":
        # prefer using the form class if you want validation
        # here we use minimal direct create to keep it simple
        date = request.POST.get("date")
        bp = request.POST.get("bp")
        sugar = request.POST.get("sugar")
        notes = request.POST.get("notes", "")

        if not date:
            messages.error(request, "Please provide the date for the record.")
            return redirect("patient:doctor_patient_history", patient_id=patient.id)

        MedicalHistory.objects.create(
            patient=patient,
            date=date,
            bp=bp or "",
            sugar=sugar or "",
            notes=notes,
        )
        messages.success(request, "History record added successfully.")
        return redirect("patient:doctor_patient_history", patient_id=patient.id)

    # pass form_present so template shows add button/modal
    return render(request, "patient/history.html", {
        "patient": patient,
        "histories": histories,
        "form_present": True,
    })


# ===============================
# Doctor side -> Edit particular history row
# ===============================
@login_required
def doctor_edit_history(request, patient_id, history_id):
    if getattr(request.user, "role", None) not in ["doctor", "admin"]:
        return HttpResponseForbidden("Only doctors/admin can access this page.")

    patient = get_object_or_404(Patient, pk=patient_id)
    history = get_object_or_404(MedicalHistory, pk=history_id, patient=patient)

    if request.method == "POST":
        form = MedicalHistoryForm(request.POST, instance=history)
        if form.is_valid():
            form.save()
            messages.success(request, "History record updated.")
            return redirect("patient:doctor_patient_history", patient_id=patient.id)
    else:
        form = MedicalHistoryForm(instance=history)

    return render(request, "patient/doctor_edit_history.html", {
        "patient": patient,
        "form": form,
        "history": history,
    })


# ===============================
# Doctor side -> Delete history row
# ===============================
@login_required
def doctor_delete_history(request, patient_id, history_id):
    if getattr(request.user, "role", None) not in ["doctor", "admin"]:
        return HttpResponseForbidden("Only doctors/admin can access this page.")

    patient = get_object_or_404(Patient, pk=patient_id)
    history = get_object_or_404(MedicalHistory, pk=history_id, patient=patient)

    if request.method == "POST":
        history.delete()
        messages.success(request, "History record deleted.")
        return redirect("patient:doctor_patient_history", patient_id=patient.id)

    return render(request, "patient/doctor_confirm_delete_history.html", {
        "patient": patient,
        "history": history,
    })
