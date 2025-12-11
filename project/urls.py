from django.contrib import admin
from django.urls import path, include
from django.views.generic import RedirectView
from django.conf import settings
from django.conf.urls.static import static

from .views import test   # 👈 आता ही line चालेल

urlpatterns = [
    path("", RedirectView.as_view(pattern_name="users:login", permanent=False), name="root"),
    path("list/", RedirectView.as_view(pattern_name="patient:dashboard", permanent=False), name="list"),

    path("admin/", admin.site.urls),
    path("users/", include("users.urls")),
    path("doctor/", include("doctor.urls")),
    path("patient/", include("patient.urls")),
    path("adminapp/", include("adminapp.urls")),
    path("api/", include("api.urls")),

    path("test/", test, name="test"),  # ✅
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)
