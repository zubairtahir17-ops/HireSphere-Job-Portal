from django.contrib import admin

from .models import CandidateProfile, Company, JobPost, SavedJob


@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ("name", "owner", "industry", "location", "created_at")
    list_filter = ("industry", "location", "created_at")
    search_fields = ("name", "industry", "location", "owner__username", "owner__email")
    readonly_fields = ("created_at",)
    autocomplete_fields = ("owner",)
    date_hierarchy = "created_at"


@admin.register(CandidateProfile)
class CandidateProfileAdmin(admin.ModelAdmin):
    list_display = ("full_name", "user", "headline", "location", "updated_at")
    list_filter = ("location", "updated_at")
    search_fields = ("full_name", "headline", "skills", "user__username", "user__email")
    readonly_fields = ("updated_at",)
    autocomplete_fields = ("user",)


@admin.register(JobPost)
class JobPostAdmin(admin.ModelAdmin):
    list_display = (
        "title", "company", "location", "employment_type", "work_mode",
        "is_active", "deadline", "created_at",
    )
    list_filter = ("work_mode", "employment_type", "is_active", "created_at")
    search_fields = ("title", "company__name", "location", "description")
    list_editable = ("is_active",)
    readonly_fields = ("created_at", "updated_at")
    autocomplete_fields = ("company",)
    date_hierarchy = "created_at"


@admin.register(SavedJob)
class SavedJobAdmin(admin.ModelAdmin):
    list_display = ("candidate", "job", "created_at")
    list_filter = ("created_at",)
    search_fields = (
        "candidate__full_name", "candidate__user__email", "job__title", "job__company__name",
    )
    readonly_fields = ("created_at",)
    autocomplete_fields = ("candidate", "job")
