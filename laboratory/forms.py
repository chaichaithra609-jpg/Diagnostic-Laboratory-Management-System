from django import forms
from django.contrib.auth.forms import AuthenticationForm
from .models import Patient, Doctor, LaboratoryTest, TestOrder, DiagnosticReport

class RoleLoginForm(AuthenticationForm):
    ROLE_CHOICES = [
        ("ADMIN", "Administrator"),
        ("DOCTOR", "Doctor"),
        ("PATIENT", "Patient"),
        ("STAFF", "Staff"),
    ]
    role = forms.ChoiceField(choices=ROLE_CHOICES)

    def confirm_login_allowed(self, user):
        super().confirm_login_allowed(user)
        selected = self.cleaned_data.get("role")
        actual = "ADMIN" if user.is_superuser else user.role
        if actual != selected:
            raise forms.ValidationError("The selected account type does not match this username.")

class PatientForm(forms.ModelForm):
    class Meta:
        model = Patient
        fields = ["full_name", "age", "gender", "phone", "email", "address",
                  "blood_group", "emergency_contact_name", "emergency_contact_number",
                  "allergies", "linked_user"]

class TestForm(forms.ModelForm):
    class Meta:
        model = LaboratoryTest
        fields = ["name", "description", "price", "sample_type", "is_active"]

class TestOrderForm(forms.ModelForm):
    class Meta:
        model = TestOrder
        fields = ["patient", "test", "doctor", "status", "notes"]

class ReportForm(forms.ModelForm):
    class Meta:
        model = DiagnosticReport
        fields = ["order", "result_summary", "remarks"]


class DoctorForm(forms.ModelForm):
    class Meta:
        model = Doctor
        fields = ["full_name", "specialization", "phone", "email", "linked_user"]
