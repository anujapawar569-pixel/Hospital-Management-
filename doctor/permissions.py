# doctor/permissions.py
from rest_framework import permissions
from .models import Doctor

class IsOwnDoctorOrAdmin(permissions.BasePermission):
    """
    Logged-in doctor फक्त स्वतःचा Doctor record update/delete करू शकतो.
    Admin (staff) सर्वांवर करू शकतो.
    List / Retrieve (GET) सगळ्यांना allow.
    """

    def has_permission(self, request, view):
        # only logged-in users allow
        return bool(request.user and request.user.is_authenticated)

    def has_object_permission(self, request, view, obj):
        # GET, HEAD, OPTIONS -> allow (list / detail पाहू शकतो)
        if request.method in permissions.SAFE_METHODS:
            return True

        # if admin/staff login then full access
        if request.user.is_staff:
            return True

        # if dr login then allow
        if isinstance(obj, Doctor):
            return obj.user == request.user

        return False
