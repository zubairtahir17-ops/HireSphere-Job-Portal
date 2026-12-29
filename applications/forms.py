from django import forms
from django.utils import timezone
from .models import Application, InterviewSlot


class ApplicationForm(forms.ModelForm):
    class Meta:
        model = Application
        fields = ("cover_letter",)
        widgets = {"cover_letter": forms.Textarea(attrs={"rows": 5, "placeholder": "Tell the recruiter why you're a strong fit..."})}


class InterviewSlotForm(forms.ModelForm):
    scheduled_at = forms.DateTimeField(
        input_formats=["%Y-%m-%dT%H:%M"],
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}),
    )

    class Meta:
        model = InterviewSlot
        fields = ("scheduled_at", "duration_minutes", "meeting_link", "notes")
        widgets = {"notes": forms.Textarea(attrs={"rows": 3})}

    def clean_scheduled_at(self):
        value = self.cleaned_data["scheduled_at"]
        if value <= timezone.now():
            raise forms.ValidationError("Choose a future date and time for the interview.")
        return value

    def clean_duration_minutes(self):
        value = self.cleaned_data["duration_minutes"]
        if not 15 <= value <= 240:
            raise forms.ValidationError("Interview duration must be between 15 and 240 minutes.")
        return value
