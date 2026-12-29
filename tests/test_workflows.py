import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from jobs.models import Company, JobPost

User = get_user_model()


@pytest.mark.django_db
def test_candidate_cannot_open_recruiter_company_management(client):
    candidate = User.objects.create_user(
        username="candidate_workflow", email="candidate-workflow@test.com",
        password="StrongPass123!", role="candidate",
    )
    client.force_login(candidate)
    response = client.get(reverse("jobs:companies"))
    assert response.status_code == 302
    assert response.url == reverse("accounts:dashboard")


@pytest.mark.django_db
def test_recruiter_can_view_own_companies(client):
    recruiter = User.objects.create_user(
        username="recruiter_workflow", email="recruiter-workflow@test.com",
        password="StrongPass123!", role="recruiter",
    )
    Company.objects.create(owner=recruiter, name="Workflow Labs", location="Lahore")
    client.force_login(recruiter)
    response = client.get(reverse("jobs:companies"))
    assert response.status_code == 200
    assert b"Workflow Labs" in response.content


@pytest.mark.django_db
def test_recruiter_cannot_edit_another_recruiters_company(client):
    owner = User.objects.create_user(
        username="company_owner", email="owner-workflow@test.com",
        password="StrongPass123!", role="recruiter",
    )
    other = User.objects.create_user(
        username="other_recruiter", email="other-workflow@test.com",
        password="StrongPass123!", role="recruiter",
    )
    company = Company.objects.create(owner=owner, name="Private Company", location="Lahore")
    client.force_login(other)
    response = client.get(reverse("jobs:company_edit", args=[company.pk]))
    assert response.status_code == 404


@pytest.mark.django_db
def test_recruiter_cannot_edit_candidate_profile(client):
    recruiter = User.objects.create_user(
        username="profile_recruiter", email="profile-recruiter@test.com",
        password="StrongPass123!", role="recruiter",
    )
    client.force_login(recruiter)
    response = client.get(reverse("accounts:profile_edit"))
    assert response.status_code == 302
    assert response.url == reverse("accounts:dashboard")


@pytest.mark.django_db
def test_recruiter_can_search_own_applicant_pipeline(client):
    recruiter = User.objects.create_user(
        username="pipeline_recruiter", email="pipeline-recruiter@test.com",
        password="StrongPass123!", role="recruiter",
    )
    company = Company.objects.create(owner=recruiter, name="Pipeline Co", location="Lahore")
    JobPost.objects.create(company=company, title="Backend Engineer", description="Django", location="Remote")
    client.force_login(recruiter)
    response = client.get(reverse("applications:recruiter_applicants"), {"q": "No Such Candidate"})
    assert response.status_code == 200
    assert b"No applicants in this view" in response.content
