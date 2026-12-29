import pytest
from django.urls import reverse
from django.contrib.auth import get_user_model
from jobs.models import Company, JobPost
User = get_user_model()

@pytest.mark.django_db
def test_home_page_loads(client):
    response = client.get(reverse("jobs:home"))
    assert response.status_code == 200

@pytest.mark.django_db
def test_job_list_search_filters_results(client):
    recruiter = User.objects.create_user(username="r", password="StrongPass123!", role="recruiter")
    company = Company.objects.create(owner=recruiter, name="Bright Labs", location="Lahore")
    JobPost.objects.create(company=company, title="Python Developer", description="Django", location="Lahore")
    JobPost.objects.create(company=company, title="Designer", description="UI", location="Karachi")
    response = client.get(reverse("jobs:list"), {"q": "Python"})
    assert response.status_code == 200
    assert b"Python Developer" in response.content
    assert b"Designer" not in response.content
