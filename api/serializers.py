from rest_framework import serializers
from jobs.models import Company, JobPost
from applications.models import Application, InterviewSlot


class CompanySerializer(serializers.ModelSerializer):
    class Meta:
        model = Company
        fields = ("id", "name", "website", "industry", "location", "description", "logo", "created_at")
        read_only_fields = ("id", "created_at")


class JobPostSerializer(serializers.ModelSerializer):
    company_name = serializers.CharField(source="company.name", read_only=True)

    class Meta:
        model = JobPost
        fields = (
            "id", "company", "company_name", "title", "description", "requirements",
            "location", "employment_type", "work_mode", "salary_min", "salary_max",
            "deadline", "is_active", "created_at", "updated_at",
        )
        read_only_fields = ("id", "created_at", "updated_at")

    def validate(self, attrs):
        salary_min = attrs.get("salary_min", getattr(self.instance, "salary_min", None))
        salary_max = attrs.get("salary_max", getattr(self.instance, "salary_max", None))
        if salary_min is not None and salary_max is not None and salary_max < salary_min:
            raise serializers.ValidationError({"salary_max": "Maximum salary cannot be lower than minimum salary."})
        return attrs


class ApplicationSerializer(serializers.ModelSerializer):
    candidate_name = serializers.CharField(source="candidate.full_name", read_only=True)
    job_title = serializers.CharField(source="job.title", read_only=True)
    company_name = serializers.CharField(source="job.company.name", read_only=True)

    class Meta:
        model = Application
        fields = (
            "id", "candidate", "candidate_name", "job", "job_title", "company_name",
            "cover_letter", "status", "resume_snapshot", "applied_at", "updated_at",
        )
        read_only_fields = (
            "id", "candidate", "job", "candidate_name", "job_title", "company_name",
            "cover_letter", "resume_snapshot", "applied_at", "updated_at",
        )

    def validate_status(self, new_status):
        current = self.instance.status if self.instance else Application.Status.APPLIED
        allowed = {
            Application.Status.APPLIED: {Application.Status.SHORTLISTED, Application.Status.REJECTED},
            Application.Status.SHORTLISTED: {Application.Status.INTERVIEWED, Application.Status.REJECTED},
            Application.Status.INTERVIEWED: {Application.Status.HIRED, Application.Status.REJECTED},
            Application.Status.HIRED: set(),
            Application.Status.REJECTED: set(),
        }
        if new_status != current and new_status not in allowed.get(current, set()):
            raise serializers.ValidationError(
                f"Cannot change status from '{current}' to '{new_status}'."
            )
        return new_status


class InterviewSlotSerializer(serializers.ModelSerializer):
    candidate_name = serializers.CharField(source="application.candidate.full_name", read_only=True)
    job_title = serializers.CharField(source="application.job.title", read_only=True)

    class Meta:
        model = InterviewSlot
        fields = (
            "id", "application", "candidate_name", "job_title", "scheduled_at",
            "duration_minutes", "meeting_link", "notes", "created_at", "is_upcoming",
        )
        read_only_fields = ("id", "candidate_name", "job_title", "created_at", "is_upcoming")

    def validate_scheduled_at(self, value):
        from django.utils import timezone
        if value <= timezone.now():
            raise serializers.ValidationError("Interview must be scheduled for a future date and time.")
        return value

    def validate_duration_minutes(self, value):
        if not 15 <= value <= 240:
            raise serializers.ValidationError("Interview duration must be between 15 and 240 minutes.")
        return value
