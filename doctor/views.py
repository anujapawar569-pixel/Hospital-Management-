# doctor/views.py

from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponseForbidden

from .models import Doctor
from .forms import DoctorForm


# ===============================
# Doctor Dashboard (After Login)
# ===============================
@login_required
def doctor_dashboard(request):
    """
    Doctor login झाल्यावर दिसणारा dashboard.
    Doctor profile नसल्यास error न देता मेसेज दाखवेल.
    """
    if getattr(request.user, "role", None) != "doctor":
        return HttpResponseForbidden("Only doctors can access this page.")

    doctor = Doctor.objects.filter(user=request.user).first()

    if not doctor:
        messages.error(
            request,
            "No doctor profile found for this account. Please contact admin."
        )
        return render(request, "doctor/dashboard.html", {"doctor": None})

    return render(request, "doctor/dashboard.html", {"doctor": doctor})


# ===============================
# Doctor Profile Page (My Profile)
# ===============================
@login_required
def doctor_profile(request):
    """
    Doctor च्या profile वर click केल्यावर त्याची complete माहिती.
    Profile नसेल तर dashboard वर मेसेज.
    """
    if getattr(request.user, "role", None) != "doctor":
        return HttpResponseForbidden("Only doctors can access this page.")

    doctor = Doctor.objects.filter(user=request.user).first()

    if not doctor:
        messages.error(request, "No doctor profile found for this account.")
        return redirect("doctor:dashboard")

    return render(request, "doctor/profile.html", {"doctor": doctor})


# ===============================
# Admin/Doctor View Doctor List
# ===============================
@login_required
def doctor_list(request):
    """
    Doctors List:
    - admin + doctor दोघांनाही दिसेल
    - पण update/delete links फक्त admin साठी template मध्येच
    """
    if getattr(request.user, "role", None) not in ["admin", "doctor"]:
        return HttpResponseForbidden("Not allowed.")

    doctors = Doctor.objects.all().order_by("id")
    return render(request, "doctor/list.html", {"doctors": doctors})


# ===============================
# Admin Create Doctor
# ===============================
@login_required
def doctor_create(request):
    if getattr(request.user, "role", None) != "admin":
        return HttpResponseForbidden("Only admin can create doctors.")

    if request.method == "POST":
        form = DoctorForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor created successfully.")
            return redirect("doctor:list")
    else:
        form = DoctorForm()

    return render(request, "doctor/create.html", {"form": form})


# ===============================
# Update Doctor
# ===============================
@login_required
def doctor_update(request, pk):
    """
    Doctor update rules:
    - Admin: कोणताही doctor update करू शकतो
    - Doctor role: फक्त स्वतःचा profile (doctor.user == request.user) update करू शकतो
    - बाकी users: 403 Forbidden
    """
    doctor = get_object_or_404(Doctor, pk=pk)
    role = getattr(request.user, "role", None)

    # जर admin नाही आणि doctor नाही -> direct forbidden
    if role not in ["admin", "doctor"]:
        return HttpResponseForbidden("Not allowed to update doctor details.")

    # जर normal doctor असेल तर फक्त स्वतःचा record update करू दे
    if role == "doctor" and doctor.user != request.user:
        return HttpResponseForbidden("You can only update your own profile.")

    # इथे आल्यावर:
    # - admin आहे  किंवा
    # - लॉग-इन doctor चाच doctor record आहे
    if request.method == "POST":
        form = DoctorForm(request.POST, instance=doctor)
        if form.is_valid():
            form.save()
            messages.success(request, "Doctor details updated successfully.")
            return redirect("doctor:dashboard" if role == "doctor" else "doctor:list")
    else:
        form = DoctorForm(instance=doctor)

    return render(request, "doctor/update.html", {"form": form, "doctor": doctor})


# ===============================
# Delete Doctor (Admin only)
# ===============================
@login_required
def doctor_delete(request, pk):
    if getattr(request.user, "role", None) != "admin":
        return HttpResponseForbidden("Only admin can delete doctors.")

    doctor = get_object_or_404(Doctor, pk=pk)

    if request.method == "POST":
        doctor.delete()
        messages.success(request, "Doctor deleted successfully.")
        return redirect("doctor:list")

    return render(request, "doctor/confirm_delete.html", {"doctor": doctor})
