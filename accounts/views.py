from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect
from django.utils import timezone
from jobs.models import CandidateProfile, JobPost, SavedJob
from applications.models import Application, InterviewSlot
from .forms import SignupForm, CandidateProfileForm


def signup(request):
    if request.user.is_authenticated:
        return redirect("accounts:dashboard")
    form = SignupForm(request.POST or None)
    if request.method == "POST" and form.is_valid():
        user = form.save()
        if user.role == user.Role.CANDIDATE:
            CandidateProfile.objects.get_or_create(
                user=user,
                defaults={"full_name": user.get_full_name() or user.username},
            )
        login(request, user)
        messages.success(request, "Welcome to HireSphere. Your workspace is ready.")
        return redirect("accounts:dashboard")
    return render(request, "accounts/signup.html", {"form": form})


class PortalLoginView(LoginView):
    template_name = "accounts/login.html"
    redirect_authenticated_user = True


@login_required
def dashboard(request):
    if request.user.role == "recruiter":
        jobs = JobPost.objects.filter(company__owner=request.user).select_related("company")
        active_jobs = jobs.filter(is_active=True)
        applications = Application.objects.filter(
            job__company__owner=request.user
        ).select_related("job", "candidate__user")
        companies = request.user.companies.all().order_by("name")
        context = {
            "jobs": jobs[:6],
            "companies": companies,
            "applications": applications[:8],
            "job_count": active_jobs.count(),
            "total_job_count": jobs.count(),
            "app_count": applications.count(),
            "shortlisted_count": applications.filter(status=Application.Status.SHORTLISTED).count(),
        }
        return render(request, "accounts/recruiter_dashboard.html", context)

    profile, _ = CandidateProfile.objects.get_or_create(
        user=request.user, defaults={"full_name": request.user.username}
    )
    apps = Application.objects.filter(candidate=profile).select_related("job", "job__company")
    interviews = InterviewSlot.objects.filter(
        application__candidate=profile,
        scheduled_at__gte=timezone.now(),
    ).select_related("application__job", "application__job__company")[:5]
    return render(request, "accounts/candidate_dashboard.html", {
        "profile": profile,
        "applications": apps[:6],
        "application_count": apps.count(),
        "saved_count": SavedJob.objects.filter(candidate=profile).count(),
        "recommended_jobs": JobPost.objects.filter(is_active=True).select_related("company")[:4],
        "upcoming_interviews": interviews,
    })


@login_required
def edit_profile(request):
    if request.user.role != "candidate":
        messages.error(request, "Only candidate accounts can edit a candidate profile.")
        return redirect("accounts:dashboard")
    profile, _ = CandidateProfile.objects.get_or_create(
        user=request.user, defaults={"full_name": request.user.username}
    )
    form = CandidateProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "Your candidate profile has been updated.")
        return redirect("accounts:dashboard")
    return render(request, "accounts/profile_edit.html", {"form": form})
