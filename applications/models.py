from django.db import models
from django.utils import timezone
from jobs.models import CandidateProfile, JobPost

class Application(models.Model):
    class Status(models.TextChoices):
        APPLIED = "applied", "Applied"
        SHORTLISTED = "shortlisted", "Shortlisted"
        INTERVIEWED = "interviewed", "Interviewed"
        HIRED = "hired", "Hired"
        REJECTED = "rejected", "Rejected"
    candidate = models.ForeignKey(CandidateProfile, on_delete=models.CASCADE, related_name="applications")
    job = models.ForeignKey(JobPost, on_delete=models.CASCADE, related_name="applications")
    cover_letter = models.TextField(blank=True)
    resume_snapshot = models.FileField(upload_to="application_resumes/", blank=True, null=True)
    status = models.CharField(max_length=20, choices=Status.choices, default=Status.APPLIED)
    applied_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    class Meta:
        ordering = ("-applied_at",)
        constraints = [models.UniqueConstraint(fields=("candidate", "job"), name="unique_candidate_application")]
    def __str__(self): return f"{self.candidate} → {self.job}"

class InterviewSlot(models.Model):
    application = models.ForeignKey(Application, on_delete=models.CASCADE, related_name="interviews")
    scheduled_at = models.DateTimeField()
    duration_minutes = models.PositiveSmallIntegerField(default=30)
    meeting_link = models.URLField(blank=True)
    notes = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        ordering = ("scheduled_at",)
    @property
    def is_upcoming(self): return self.scheduled_at >= timezone.now()
    def __str__(self): return f"Interview: {self.application} at {self.scheduled_at}"
