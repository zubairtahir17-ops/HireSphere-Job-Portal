import pytest
from django.contrib.auth import get_user_model
from rest_framework.test import APIClient
from jobs.models import Company, JobPost, CandidateProfile
from applications.models import Application

User = get_user_model()


@pytest.mark.django_db
def test_recruiter_api_returns_401_without_token():
    response = APIClient().get("/api/jobs/")
    assert response.status_code == 401


@pytest.mark.django_db
def test_candidate_cannot_use_recruiter_api():
    candidate = User.objects.create_user(
        username="api_candidate", email="api_candidate@example.com",
        password="StrongPass123!", role="candidate"
    )
    client = APIClient()
    client.force_authenticate(user=candidate)
    response = client.get("/api/companies/")
    assert response.status_code == 403


@pytest.mark.django_db
def test_recruiter_sees_only_own_companies_and_jobs():
    r1 = User.objects.create_user(
        username="api_r1", email="api_r1@example.com",
        password="StrongPass123!", role="recruiter"
    )
    r2 = User.objects.create_user(
        username="api_r2", email="api_r2@example.com",
        password="StrongPass123!", role="recruiter"
    )
    own = Company.objects.create(owner=r1, name="Own Co", location="Lahore")
    other = Company.objects.create(owner=r2, name="Other Co", location="Karachi")
    JobPost.objects.create(company=own, title="Own Job", description="Role", location="Lahore")
    JobPost.objects.create(company=other, title="Other Job", description="Role", location="Karachi")
    client = APIClient()
    client.force_authenticate(user=r1)
    companies = client.get("/api/companies/")
    jobs = client.get("/api/jobs/")
    assert [item["name"] for item in companies.data] == ["Own Co"]
    assert [item["title"] for item in jobs.data] == ["Own Job"]


@pytest.mark.django_db
def test_recruiter_cannot_create_job_for_another_company():
    r1 = User.objects.create_user(
        username="api_owner", email="api_owner@example.com",
        password="StrongPass123!", role="recruiter"
    )
    r2 = User.objects.create_user(
        username="api_other", email="api_other@example.com",
        password="StrongPass123!", role="recruiter"
    )
    company = Company.objects.create(owner=r2, name="Not Mine", location="Lahore")
    client = APIClient()
    client.force_authenticate(user=r1)
    response = client.post("/api/jobs/", {
        "company": company.pk, "title": "Backend Developer", "description": "Build APIs",
        "location": "Lahore", "employment_type": "full_time", "work_mode": "onsite",
    }, format="json")
    assert response.status_code == 403


@pytest.mark.django_db
def test_application_status_api_enforces_valid_transition():
    recruiter = User.objects.create_user(
        username="api_recruiter", email="api_recruiter@example.com",
        password="StrongPass123!", role="recruiter"
    )
    candidate_user = User.objects.create_user(
        username="api_user", email="api_user@example.com",
        password="StrongPass123!", role="candidate"
    )
    company = Company.objects.create(owner=recruiter, name="API Co", location="Lahore")
    job = JobPost.objects.create(company=company, title="Developer", description="Build", location="Lahore")
    profile = CandidateProfile.objects.create(user=candidate_user, full_name="API Candidate")
    application = Application.objects.create(candidate=profile, job=job)
    client = APIClient()
    client.force_authenticate(user=recruiter)
    good = client.patch(f"/api/applications/{application.pk}/", {"status": "shortlisted"}, format="json")
    assert good.status_code == 200
    bad = client.patch(f"/api/applications/{application.pk}/", {"status": "hired"}, format="json")
    assert bad.status_code == 400


@pytest.mark.django_db
def test_schema_and_swagger_pages_are_available(client):
    schema = client.get("/api/schema/")
    docs = client.get("/api/docs/")
    assert schema.status_code == 200
    assert docs.status_code == 200
