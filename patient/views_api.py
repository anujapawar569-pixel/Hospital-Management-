# patient/views_api.py
from rest_framework import viewsets
from .models import Patient
from .serializers import PatientSerializer

class PatientViewSet(viewsets.ModelViewSet):
    # don't use select_related('user'/'account') if the model doesn't have those FKs
    # use prefetch_related for reverse FK histories if desired (but optional)
    queryset = Patient.objects.prefetch_related('histories').all()
    serializer_class = PatientSerializer
