from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("values.urls")),   # everything in values/urls.py lives under /api/
]
