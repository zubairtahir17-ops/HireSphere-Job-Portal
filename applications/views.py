from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied
from django.db import IntegrityError, transaction
from django.db.models import Q
from django.shortcuts import get_object_or_404, render, redirect
from django.utils import timezone
from django.views.decorators.http import require_POST

from accounts.models import User
from jobs.models import CandidateProfile, JobPost
from jobs.views import recruiter_required
from .models import Application, InterviewSlot
from .forms import ApplicationForm, InterviewSlotForm


@login_required
def apply_job(request, pk):
    if request.user.role != User.Role.CANDIDATE:
        messages.error(request, "Only candidate accounts can apply for jobs.")
        return redirect("jobs:detail", pk=pk)
    job = get_object_or_404(JobPost, pk=pk, is_active=True)
    candidate, _ = CandidateProfile.objects.get_or_create(user=request.user, defaults={"full_name": request.user.username})
    if Application.objects.filter(candidate=candidate, job=job).exists():
        messages.info(request, "You've already applied to this job.")
        return redirect("jobs:detail", pk=pk)
    form = ApplicationForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        try:
            with transaction.atomic():
                app = form.save(commit=False)
                app.candidate, app.job = candidate, job
                if candidate.resume:
                    app.resume_snapshot = candidate.resume
                app.save()
        except IntegrityError:
            messages.info(request, "Your application has already been received.")
            return redirect("jobs:detail", pk=pk)
        messages.success(request, "Application submitted. Track its progress from your dashboard.")
        return redirect("applications:detail", pk=app.pk)
    return render(request, "applications/apply.html", {"form": form, "job": job})


@login_required
def my_applications(request):
    if request.user.role != User.Role.CANDIDATE:
        return redirect("accounts:dashboard")
    candidate, _ = CandidateProfile.objects.get_or_create(user=request.user, defaults={"full_name": request.user.username})
    apps = Application.objects.filter(candidate=candidate).select_related("job", "job__company").prefetch_related("interviews")
    return render(request, "applications/my_applications.html", {"applications": apps})


@login_required
def application_detail(request, pk):
    app = get_object_or_404(Application.objects.select_related("candidate__user", "job", "job__company").prefetch_related("interviews"), pk=pk)
    allowed = request.user == app.candidate.user or (request.user.role == User.Role.RECRUITER and app.job.company.owner == request.user) or request.user.is_staff
    if not allowed:
        raise PermissionDenied("You do not have permission to view this application.")
    return render(request, "applications/application_detail.html", {"application": app})


@recruiter_required
def recruiter_applicants(request):
    apps = Application.objects.filter(job__company__owner=request.user).select_related("candidate__user", "job", "job__company").prefetch_related("interviews")
    status = request.GET.get("status", "")
    q = request.GET.get("q", "").strip()
    job_id = request.GET.get("job", "")
    if status in dict(Application.Status.choices):
        apps = apps.filter(status=status)
    else:
        status = ""
    if q:
        apps = apps.filter(Q(candidate__full_name__icontains=q) | Q(candidate__user__email__icontains=q) | Q(job__title__icontains=q))
    recruiter_jobs = JobPost.objects.filter(company__owner=request.user).order_by("title")
    if job_id.isdigit():
        apps = apps.filter(job_id=int(job_id))
    else:
        job_id = ""
    return render(request, "applications/recruiter_applicants.html", {"applications": apps, "selected_status": status, "statuses": Application.Status.choices, "q": q, "selected_job": job_id, "recruiter_jobs": recruiter_jobs})


@recruiter_required
@require_POST
def update_status(request, pk):
    app = get_object_or_404(Application, pk=pk, job__company__owner=request.user)
    new_status = request.POST.get("status")
    valid = dict(Application.Status.choices)
    allowed_transitions = {
        Application.Status.APPLIED: {Application.Status.SHORTLISTED, Application.Status.REJECTED},
        Application.Status.SHORTLISTED: {Application.Status.INTERVIEWED, Application.Status.REJECTED},
        Application.Status.INTERVIEWED: {Application.Status.HIRED, Application.Status.REJECTED},
        Application.Status.HIRED: set(),
        Application.Status.REJECTED: set(),
    }
    if new_status == app.status:
        messages.info(request, "Application already has that status.")
    elif new_status in allowed_transitions.get(app.status, set()):
        app.status = new_status
        app.save(update_fields=["status", "updated_at"])
        messages.success(request, f"Application moved to {valid[new_status]}.")
    else:
        messages.error(request, "That status change is not allowed. Follow the application pipeline.")
    return redirect("applications:recruiter_applicants")


@recruiter_required
def schedule_interview(request, pk):
    app = get_object_or_404(Application, pk=pk, job__company__owner=request.user)
    form = InterviewSlotForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        slot = form.save(commit=False)
        slot.application = app
        slot.save()
        if app.status in (Application.Status.APPLIED, Application.Status.SHORTLISTED):
            app.status = Application.Status.INTERVIEWED
            app.save(update_fields=["status", "updated_at"])
        messages.success(request, "Interview scheduled successfully.")
        return redirect("applications:detail", pk=app.pk)
    return render(request, "applications/interview_form.html", {"form": form, "application": app, "page_heading": "Schedule interview"})


@recruiter_required
def edit_interview(request, pk):
    slot = get_object_or_404(InterviewSlot.objects.select_related("application", "application__job", "application__candidate"), pk=pk, application__job__company__owner=request.user)
    form = InterviewSlotForm(request.POST or None, instance=slot)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Interview details updated.")
        return redirect("applications:detail", pk=slot.application_id)
    return render(request, "applications/interview_form.html", {"form": form, "application": slot.application, "page_heading": "Reschedule interview"})


@recruiter_required
@require_POST
def cancel_interview(request, pk):
    slot = get_object_or_404(InterviewSlot, pk=pk, application__job__company__owner=request.user)
    application_id = slot.application_id
    slot.delete()
    messages.success(request, "Interview cancelled.")
    return redirect("applications:detail", pk=application_id)
