from django import forms
from .models import Company, JobPost
class JobPostForm(forms.ModelForm):
    class Meta:
        model = JobPost
        fields = ("company", "title", "description", "requirements", "location", "employment_type", "work_mode", "salary_min", "salary_max", "deadline", "is_active")
        widgets = {"description": forms.Textarea(attrs={"rows": 5}), "requirements": forms.Textarea(attrs={"rows": 4}), "deadline": forms.DateInput(attrs={"type": "date"})}
class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ("name", "website", "industry", "location", "description", "logo")
        widgets = {"description": forms.Textarea(attrs={"rows": 4})}
