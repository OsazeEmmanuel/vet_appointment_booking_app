from django import forms
from .models import Appointment
from django.utils import timezone
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField()
    picture = forms.ImageField(max_length=500)
    class Meta:
        model = User
        fields = ["username", "email", "password1", "password2", "picture"]

    def save(self, commit=True):
        user = super().save(commit=commit)

        # Ensure profile exists
        profile, created = Profile.objects.get_or_create(user=user)

        # Assign profile fields from form
        if self.cleaned_data.get("picture"):
            profile.picture= self.cleaned_data.get("picture")

        if commit:
            profile.save()

        return user



class AppointmentForm(forms.ModelForm):
    appointment_date = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"}),
        input_formats=["%Y-%m-%dT%H:%M"],
        help_text="Pick a future date & time."
    )

    class Meta:
        model = Appointment
        fields = ("pet_type", "pet_name", "address", "appointment_date")


    def clean_date(self):
        dt = self.cleaned_data["appointment_date"]
        if dt <= timezone.now():
            raise forms.ValidationError("Appointment time must be in the future.")
        return dt
