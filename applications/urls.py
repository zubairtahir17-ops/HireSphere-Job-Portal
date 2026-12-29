from django.urls import path
from . import views

app_name = "applications"
urlpatterns = [
    path("jobs/<int:pk>/apply/", views.apply_job, name="apply"),
    path("applications/", views.my_applications, name="mine"),
    path("applications/<int:pk>/", views.application_detail, name="detail"),
    path("recruiter/applicants/", views.recruiter_applicants, name="recruiter_applicants"),
    path("recruiter/applications/<int:pk>/status/", views.update_status, name="update_status"),
    path("recruiter/applications/<int:pk>/interview/", views.schedule_interview, name="schedule_interview"),
    path("recruiter/interviews/<int:pk>/edit/", views.edit_interview, name="edit_interview"),
    path("recruiter/interviews/<int:pk>/cancel/", views.cancel_interview, name="cancel_interview"),
]
