from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from users.models import User

@login_required
def dashboard(request):
    doctors = User.objects.filter(role='doctor')
    patients = User.objects.filter(role='patient')
    return render(request, "adminapp/dashboard.html", {
        "doctors": doctors,
        "patients": patients,
    })
