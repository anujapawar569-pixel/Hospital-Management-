# users/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from users.models import User   # custom User model वापरत असशील तर

def user_login(request):
    print("### LOGIN PAGE RENDERED ###")  # debug to confirm template
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)

        if user:
            login(request, user)
            role = getattr(user, "role", None)

            if role == "doctor":
                return redirect("doctor:dashboard")
            elif role == "patient":
                return redirect("patient:dashboard")
            elif role == "admin":
                return redirect("adminapp:dashboard")
            else:
                messages.error(request, "Role not set in user.")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "users/login.html")


def user_logout(request):
    logout(request)
    return redirect("users:login")


def signup_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        role = request.POST.get("role")

        if not username or not password or not role:
            messages.error(request, "All fields are required.")
            return redirect("users:signup")

        user = User.objects.create_user(
            username=username,
            password=password,
            role=role
        )
        messages.success(request, "Account created! Please login.")
        return redirect("users:login")

    return render(request, "users/signup.html")
