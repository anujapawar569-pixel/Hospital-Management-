# doctor/views_api.py

from rest_framework import viewsets, permissions
from rest_framework.response import Response
from rest_framework.exceptions import PermissionDenied

from .models import Doctor
from .serializers import DoctorSerializer


class DoctorViewSet(viewsets.ModelViewSet):
    """
    /api/doctors/         -> list, create
    /api/doctors/<id>/    -> retrieve, update, delete

    - GET (list/detail): कुठलाही logged-in user (doctor/admin) पाहू शकतो
    - PUT/PATCH/DELETE:
        - स्वतःचा doctor record असेल तरच
        - किंवा admin (is_staff=True)
    """

    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    permission_classes = [permissions.IsAuthenticated]

    def list(self, request, *args, **kwargs):
        doctors = self.get_queryset()
        serializer = self.get_serializer(doctors, many=True)
        return Response({
            "status": "Success",
            "count": doctors.count(),
            "data": serializer.data
        })

    def perform_update(self, serializer):
        doctor = self.get_object()
        user = self.request.user

        if user.is_staff or doctor.user == user:
            serializer.save()
        else:
            raise PermissionDenied("You are not allowed to update other doctor's profile.")

    def perform_destroy(self, instance):
        doctor = self.get_object()
        user = self.request.user

        if user.is_staff or doctor.user == user:
            instance.delete()
        else:
            raise PermissionDenied("You are not allowed to delete other doctor's profile.")
