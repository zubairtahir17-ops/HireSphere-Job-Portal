from django.urls import path
from . import views

app_name = "jobs"
urlpatterns = [
    path("", views.home, name="home"),
    path("jobs/", views.job_list, name="list"),
    path("jobs/<int:pk>/", views.job_detail, name="detail"),
    path("companies/", views.company_list, name="companies"),
    path("companies/create/", views.company_create, name="company_create"),
    path("companies/<int:pk>/edit/", views.company_edit, name="company_edit"),
    path("companies/<int:pk>/delete/", views.company_delete, name="company_delete"),
    path("jobs/create/", views.job_create, name="create"),
    path("jobs/<int:pk>/edit/", views.job_edit, name="edit"),
    path("jobs/<int:pk>/delete/", views.job_delete, name="delete"),
    path("jobs/<int:pk>/save/", views.toggle_saved, name="toggle_saved"),
    path("saved/", views.saved_jobs, name="saved"),
]
