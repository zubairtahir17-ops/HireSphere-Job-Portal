from rest_framework.routers import DefaultRouter
from .views import CompanyViewSet, JobPostViewSet, ApplicationViewSet, InterviewSlotViewSet

router = DefaultRouter()
router.register("companies", CompanyViewSet, basename="api-company")
router.register("jobs", JobPostViewSet, basename="api-job")
router.register("applications", ApplicationViewSet, basename="api-application")
router.register("interviews", InterviewSlotViewSet, basename="api-interview")
urlpatterns = router.urls
