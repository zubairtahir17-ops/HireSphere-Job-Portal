from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User
from jobs.models import CandidateProfile

class SignupForm(UserCreationForm):
    email = forms.EmailField()
    role = forms.ChoiceField(choices=User.Role.choices, widget=forms.RadioSelect)
    class Meta:
        model = User
        fields = ("username", "email", "role", "password1", "password2")

class CandidateProfileForm(forms.ModelForm):
    class Meta:
        model = CandidateProfile
        fields = ("full_name", "headline", "location", "phone", "skills", "bio", "resume")
        widgets = {"bio": forms.Textarea(attrs={"rows": 4}), "skills": forms.TextInput(attrs={"placeholder": "Python, Django, SQL"})}
