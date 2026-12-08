from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Administrator"
        DOCTOR = "DOCTOR", "Doctor"
        PATIENT = "PATIENT", "Patient"
        STAFF = "STAFF", "Staff"
    role = models.CharField(max_length=10, choices=Role.choices, default=Role.PATIENT)

    def display_role(self):
        return "Administrator" if self.is_superuser else self.get_role_display()


class Patient(models.Model):
    full_name = models.CharField(max_length=120)
    age = models.PositiveSmallIntegerField()
    gender = models.CharField(max_length=20)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    address = models.TextField(blank=True)
    blood_group = models.CharField(max_length=3, blank=True, choices=[
        ("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
        ("AB+", "AB+"), ("AB-", "AB-"), ("O+", "O+"), ("O-", "O-"),
    ])
    emergency_contact_name = models.CharField(max_length=120, blank=True)
    emergency_contact_number = models.CharField(max_length=20, blank=True)
    allergies = models.TextField(blank=True, help_text="Record known allergies, or write 'None known'.")
    registered_on = models.DateTimeField(auto_now_add=True)
    linked_user = models.OneToOneField(User, null=True, blank=True, on_delete=models.SET_NULL,
                                       related_name="patient_record")

    def __str__(self):
        return self.full_name


class Doctor(models.Model):
    full_name = models.CharField(max_length=120)
    specialization = models.CharField(max_length=100, blank=True)
    phone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    linked_user = models.OneToOneField(User, null=True, blank=True, on_delete=models.SET_NULL,
                                       related_name="doctor_record")

    def __str__(self):
        return self.full_name


class LaboratoryTest(models.Model):
    name = models.CharField(max_length=120)
    description = models.TextField(blank=True)
    price = models.DecimalField(max_digits=8, decimal_places=2, default=0)
    sample_type = models.CharField(max_length=80, blank=True)
    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.name


class TestOrder(models.Model):
    class Status(models.TextChoices):
        REQUESTED = "REQUESTED", "Requested"
        IN_PROGRESS = "IN_PROGRESS", "In progress"
        COMPLETED = "COMPLETED", "Completed"
        CANCELLED = "CANCELLED", "Cancelled"
    patient = models.ForeignKey(Patient, on_delete=models.PROTECT, related_name="orders")
    test = models.ForeignKey(LaboratoryTest, on_delete=models.PROTECT)
    doctor = models.ForeignKey(Doctor, null=True, blank=True, on_delete=models.SET_NULL)
    ordered_on = models.DateTimeField(auto_now_add=True)
    status = models.CharField(max_length=15, choices=Status.choices, default=Status.REQUESTED)
    notes = models.TextField(blank=True)

    def __str__(self):
        return f"{self.test.name} - {self.patient.full_name}"


class DiagnosticReport(models.Model):
    order = models.OneToOneField(TestOrder, on_delete=models.CASCADE, related_name="report")
    result_summary = models.TextField()
    remarks = models.TextField(blank=True)
    prepared_by = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Report: {self.order}"


class PrivacyConsent(models.Model):
    """Stores a user's recorded acceptance of the demo privacy notice."""
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="privacy_consents")
    notice_version = models.CharField(max_length=20, default="1.0")
    accepted = models.BooleanField(default=False)
    recorded_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-recorded_at"]


class AuditLog(models.Model):
    """Basic application activity log for educational demonstration."""
    user = models.ForeignKey(User, null=True, blank=True, on_delete=models.SET_NULL)
    action = models.CharField(max_length=120)
    object_type = models.CharField(max_length=80, blank=True)
    object_id = models.CharField(max_length=64, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    ip_address = models.GenericIPAddressField(null=True, blank=True)

    class Meta:
        ordering = ["-created_at"]
