from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User, Patient, Doctor, LaboratoryTest, TestOrder, DiagnosticReport, PrivacyConsent, AuditLog

@admin.register(User)
class DLMSUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (("DLMS access", {"fields": ("role",)}),)
    add_fieldsets = UserAdmin.add_fieldsets + (("DLMS access", {"fields": ("role",)}),)

@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = ("full_name", "age", "gender", "blood_group", "phone")
    search_fields = ("full_name", "phone", "email")
    list_filter = ("gender", "blood_group")

admin.site.register([Doctor, LaboratoryTest, TestOrder, DiagnosticReport, PrivacyConsent, AuditLog])
