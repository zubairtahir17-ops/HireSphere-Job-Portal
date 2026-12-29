from rest_framework import viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework import status

from jobs.models import Company, JobPost
from applications.models import Application, InterviewSlot
from .permissions import IsRecruiter
from .serializers import (
    CompanySerializer, JobPostSerializer, ApplicationSerializer, InterviewSlotSerializer,
)


class RecruiterOwnedViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated, IsRecruiter]


class CompanyViewSet(RecruiterOwnedViewSet):
    """Recruiters can create and manage only their own companies."""
    serializer_class = CompanySerializer

    def get_queryset(self):
        return Company.objects.filter(owner=self.request.user).order_by("name")

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)


class JobPostViewSet(RecruiterOwnedViewSet):
    """Recruiter-owned job postings."""
    serializer_class = JobPostSerializer

    def get_queryset(self):
        return JobPost.objects.filter(company__owner=self.request.user).select_related("company")

    def perform_create(self, serializer):
        company = serializer.validated_data["company"]
        if company.owner_id != self.request.user.id:
            raise PermissionDenied("You can only publish jobs for your own company.")
        serializer.save()

    def perform_update(self, serializer):
        company = serializer.validated_data.get("company", serializer.instance.company)
        if company.owner_id != self.request.user.id:
            raise PermissionDenied("You can only assign jobs to your own company.")
        serializer.save()


class ApplicationViewSet(RecruiterOwnedViewSet):
    """Read and update the status of applications submitted to your jobs."""
    serializer_class = ApplicationSerializer
    http_method_names = ["get", "patch", "head", "options"]

    def get_queryset(self):
        queryset = Application.objects.filter(
            job__company__owner=self.request.user
        ).select_related("candidate", "job", "job__company")
        status_filter = self.request.query_params.get("status")
        job_filter = self.request.query_params.get("job")
        if status_filter:
            queryset = queryset.filter(status=status_filter)
        if job_filter:
            queryset = queryset.filter(job_id=job_filter)
        return queryset


class InterviewSlotViewSet(RecruiterOwnedViewSet):
    """Create, view, reschedule and remove interviews for your applicants."""
    serializer_class = InterviewSlotSerializer

    def get_queryset(self):
        return InterviewSlot.objects.filter(
            application__job__company__owner=self.request.user
        ).select_related("application", "application__candidate", "application__job")

    def perform_create(self, serializer):
        application = serializer.validated_data["application"]
        if application.job.company.owner_id != self.request.user.id:
            raise PermissionDenied("Application does not belong to your company.")
        if application.status in (Application.Status.HIRED, Application.Status.REJECTED):
            raise PermissionDenied("An interview cannot be scheduled for a closed application.")
        interview = serializer.save()
        if application.status in (Application.Status.APPLIED, Application.Status.SHORTLISTED):
            application.status = Application.Status.INTERVIEWED
            application.save(update_fields=["status", "updated_at"])

    def perform_update(self, serializer):
        application = serializer.instance.application
        if "application" in serializer.validated_data:
            new_application = serializer.validated_data["application"]
            if new_application.job.company.owner_id != self.request.user.id:
                raise PermissionDenied("Application does not belong to your company.")
        serializer.save()

    @action(detail=True, methods=["post"], url_path="cancel")
    def cancel(self, request, pk=None):
        interview = self.get_object()
        interview.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
