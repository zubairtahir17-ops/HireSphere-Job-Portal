from django.contrib import admin

from .models import Application, InterviewSlot


class InterviewInline(admin.TabularInline):
    model = InterviewSlot
    extra = 0
    fields = ("scheduled_at", "duration_minutes", "meeting_link", "notes")


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "candidate", "status", "applied_at", "updated_at")
    list_filter = ("status", "applied_at", "job__company")
    search_fields = (
        "job__title", "job__company__name", "candidate__full_name",
        "candidate__user__username", "candidate__user__email",
    )
    readonly_fields = ("applied_at", "updated_at")
    autocomplete_fields = ("candidate", "job")
    list_per_page = 25
    date_hierarchy = "applied_at"
    inlines = (InterviewInline,)


@admin.register(InterviewSlot)
class InterviewSlotAdmin(admin.ModelAdmin):
    list_display = ("application", "scheduled_at", "duration_minutes", "is_upcoming")
    list_filter = ("scheduled_at", "duration_minutes")
    search_fields = (
        "application__job__title", "application__candidate__full_name",
        "application__candidate__user__email",
    )
    readonly_fields = ("created_at", "is_upcoming")
    autocomplete_fields = ("application",)
    date_hierarchy = "scheduled_at"
