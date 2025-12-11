# users/api_urls.py

from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views_api import RegisterView, CurrentUserView

urlpatterns = [
    path("register/", RegisterView.as_view(), name="api-register"),
    path("me/", CurrentUserView.as_view(), name="api-me"),

    # JWT login
    path("token/", TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path("token/refresh/", TokenRefreshView.as_view(), name="token_refresh"),
]
