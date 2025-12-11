# api/urls.py
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

from doctor.views_api import DoctorViewSet
from patient.views_api import PatientViewSet
from .views import api_login, api_test

router = DefaultRouter()
router.register(r'doctors', DoctorViewSet, basename='doctor')
router.register(r'patients', PatientViewSet, basename='patient')

urlpatterns = [
    path("", include(router.urls)),
    path("login/", api_login, name="api_login"),
    path("token-auth/", obtain_auth_token, name="token_auth"),
    path("jwt/create/", TokenObtainPairView.as_view(), name="jwt_create"),
    path("jwt/refresh/", TokenRefreshView.as_view(), name="jwt_refresh"),
    path("test/", api_test, name="api_test"),
]
