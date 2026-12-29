from functools import wraps

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect
from django.views.decorators.http import require_POST

from accounts.models import User
from .models import JobPost, Company, CandidateProfile, SavedJob
from .forms import JobPostForm, CompanyForm


def home(request):
    featured = JobPost.objects.filter(is_active=True).select_related("company")[:6]
    return render(request, "jobs/home.html", {
        "featured_jobs": featured,
        "total_jobs": JobPost.objects.filter(is_active=True).count(),
    })


def job_list(request):
    qs = JobPost.objects.filter(is_active=True).select_related("company")
    q = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    mode = request.GET.get("mode", "")
    employment = request.GET.get("type", "")
    if q:
        qs = qs.filter(
            Q(title__icontains=q) | Q(company__name__icontains=q)
            | Q(description__icontains=q) | Q(requirements__icontains=q)
        )
    if location:
        qs = qs.filter(location__icontains=location)
    if mode:
        qs = qs.filter(work_mode=mode)
    if employment:
        qs = qs.filter(employment_type=employment)
    page_obj = Paginator(qs, 9).get_page(request.GET.get("page"))
    return render(request, "jobs/job_list.html", {
        "page_obj": page_obj, "q": q, "location": location,
        "mode": mode, "employment": employment,
    })


def job_detail(request, pk):
    job = get_object_or_404(JobPost.objects.select_related("company"), pk=pk, is_active=True)
    applied = saved = False
    if request.user.is_authenticated and request.user.role == User.Role.CANDIDATE:
        profile, _ = CandidateProfile.objects.get_or_create(
            user=request.user, defaults={"full_name": request.user.username}
        )
        from applications.models import Application
        applied = Application.objects.filter(candidate=profile, job=job).exists()
        saved = SavedJob.objects.filter(candidate=profile, job=job).exists()
    return render(request, "jobs/job_detail.html", {"job": job, "applied": applied, "saved": saved})


def recruiter_required(view):
    @wraps(view)
    @login_required
    def wrapped(request, *args, **kwargs):
        if request.user.role != User.Role.RECRUITER and not request.user.is_staff:
            messages.error(request, "This area is available to recruiter accounts only.")
            return redirect("accounts:dashboard")
        return view(request, *args, **kwargs)
    return wrapped


@recruiter_required
def company_list(request):
    companies = Company.objects.filter(owner=request.user).order_by("name")
    return render(request, "jobs/company_list.html", {"companies": companies})


@recruiter_required
def company_create(request):
    form = CompanyForm(request.POST or None, request.FILES or None)
    if request.method == "POST" and form.is_valid():
        company = form.save(commit=False)
        company.owner = request.user
        company.save()
        messages.success(request, "Company profile created.")
        return redirect("jobs:companies")
    return render(request, "jobs/form_page.html", {"form": form, "heading": "Create your company profile"})


@recruiter_required
def company_edit(request, pk):
    company = get_object_or_404(Company, pk=pk, owner=request.user)
    form = CompanyForm(request.POST or None, request.FILES or None, instance=company)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Company profile updated.")
        return redirect("jobs:companies")
    return render(request, "jobs/form_page.html", {"form": form, "heading": f"Edit {company.name}"})


@recruiter_required
@require_POST
def company_delete(request, pk):
    company = get_object_or_404(Company, pk=pk, owner=request.user)
    if company.jobs.exists():
        messages.error(request, "This company has job listings. Deactivate or remove those jobs before deleting the company.")
        return redirect("jobs:companies")
    company.delete()
    messages.success(request, "Company profile deleted.")
    return redirect("jobs:companies")


@recruiter_required
def job_create(request):
    companies = Company.objects.filter(owner=request.user)
    if not companies.exists():
        messages.info(request, "Create your company profile before publishing a job.")
        return redirect("jobs:company_create")
    form = JobPostForm(request.POST or None)
    form.fields["company"].queryset = companies
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your job is now published.")
        return redirect("accounts:dashboard")
    return render(request, "jobs/form_page.html", {"form": form, "heading": "Publish a new opportunity"})


@recruiter_required
def job_edit(request, pk):
    job = get_object_or_404(JobPost, pk=pk, company__owner=request.user)
    form = JobPostForm(request.POST or None, instance=job)
    form.fields["company"].queryset = Company.objects.filter(owner=request.user)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Job updated.")
        return redirect("jobs:detail", pk=pk)
    return render(request, "jobs/form_page.html", {"form": form, "heading": "Edit job listing"})


@recruiter_required
@require_POST
def job_delete(request, pk):
    job = get_object_or_404(JobPost, pk=pk, company__owner=request.user)
    job.delete()
    messages.success(request, "Job listing deleted.")
    return redirect("accounts:dashboard")


@login_required
@require_POST
def toggle_saved(request, pk):
    if request.user.role != User.Role.CANDIDATE:
        messages.error(request, "Only candidates can save jobs.")
        return redirect("jobs:detail", pk=pk)
    profile, _ = CandidateProfile.objects.get_or_create(
        user=request.user, defaults={"full_name": request.user.username}
    )
    job = get_object_or_404(JobPost, pk=pk, is_active=True)
    saved, created = SavedJob.objects.get_or_create(candidate=profile, job=job)
    if not created:
        saved.delete()
        messages.info(request, "Job removed from your saved list.")
    else:
        messages.success(request, "Job saved for later.")
    return redirect(request.META.get("HTTP_REFERER", "jobs:list"))


@login_required
def saved_jobs(request):
    if request.user.role != User.Role.CANDIDATE:
        messages.error(request, "Saved jobs are available to candidate accounts only.")
        return redirect("accounts:dashboard")
    profile, _ = CandidateProfile.objects.get_or_create(
        user=request.user, defaults={"full_name": request.user.username}
    )
    saved = SavedJob.objects.filter(candidate=profile, job__is_active=True).select_related("job", "job__company")
    return render(request, "jobs/saved_jobs.html", {"saved_jobs": saved})
