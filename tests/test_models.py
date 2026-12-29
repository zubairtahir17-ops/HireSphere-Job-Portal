import pytest
from django.contrib.auth import get_user_model

from jobs.models import Company, JobPost, CandidateProfile
from applications.models import Application

User = get_user_model()


@pytest.mark.django_db
def test_company_can_have_multiple_jobs():

    recruiter = User.objects.create_user(
        username="recruiter",
        email="recruiter@test.com",
        password="StrongPass123!",
        role="recruiter"
    )

    company = Company.objects.create(
        owner=recruiter,
        name="Northstar",
        location="Lahore"
    )

    JobPost.objects.create(
        company=company,
        title="Django Developer",
        description="Build apps",
        location="Remote"
    )

    JobPost.objects.create(
        company=company,
        title="QA Engineer",
        description="Test apps",
        location="Lahore"
    )

    assert company.jobs.count() == 2


@pytest.mark.django_db
def test_application_starts_as_applied():

    recruiter = User.objects.create_user(
        username="r1",
        email="recruiter1@test.com",
        password="StrongPass123!",
        role="recruiter"
    )

    candidate_user = User.objects.create_user(
        username="c1",
        email="candidate1@test.com",
        password="StrongPass123!",
        role="candidate"
    )

    company = Company.objects.create(
        owner=recruiter,
        name="Acme",
        location="Lahore"
    )

    job = JobPost.objects.create(
        company=company,
        title="Engineer",
        description="Build",
        location="Lahore"
    )

    profile = CandidateProfile.objects.create(
        user=candidate_user,
        full_name="Candidate One"
    )

    application = Application.objects.create(
        candidate=profile,
        job=job
    )

    assert application.status == Application.Status.APPLIED