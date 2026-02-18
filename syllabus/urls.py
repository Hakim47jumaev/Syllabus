from django.urls import path

from . import views

app_name = "syllabus"

urlpatterns = [
    path("python/", views.python_syllabus, name="python"),
    path("cpp/", views.cpp_syllabus, name="cpp"),
]
