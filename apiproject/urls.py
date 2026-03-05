"""
Root URL configuration for the demo API project.

The API is namespaced under `/api/` and currently exposes:
- `/api/tasks/` for list and create
- `/api/tasks/<id>/` for retrieve, update, and delete
"""

from django.contrib import admin
from django.urls import include, path

urlpatterns = [
    path("admin/", admin.site.urls),
    path("api/", include("api.urls")),
]

