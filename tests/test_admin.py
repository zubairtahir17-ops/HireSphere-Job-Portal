from django.contrib import admin

from accounts.models import User
from applications.models import Application, InterviewSlot
from jobs.models import CandidateProfile, Company, JobPost, SavedJob


def test_all_hiresphere_models_are_registered_in_admin():
    models = (User, Company, CandidateProfile, JobPost, SavedJob, Application, InterviewSlot)
    assert all(admin.site.is_registered(model) for model in models)


def test_job_admin_supports_search_filter_and_quick_active_toggle():
    model_admin = admin.site._registry[JobPost]
    assert "title" in model_admin.search_fields
    assert "is_active" in model_admin.list_filter
    assert "is_active" in model_admin.list_editable


def test_application_admin_has_interview_inline():
    model_admin = admin.site._registry[Application]
    assert InterviewSlot in [inline.model for inline in model_admin.inlines]


def test_user_admin_displays_and_filters_account_role():
    model_admin = admin.site._registry[User]
    assert "role" in model_admin.list_display
    assert "role" in model_admin.list_filter
