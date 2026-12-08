from rest_framework import viewsets
from rest_framework.authentication import TokenAuthentication, SessionAuthentication
from .api_permissions import DLMSRolePermission
from .models import Patient, Doctor, LaboratoryTest, TestOrder, DiagnosticReport, AuditLog
from .serializers import (PatientSerializer, DoctorSerializer, LaboratoryTestSerializer,
                          TestOrderSerializer, DiagnosticReportSerializer)

class DLMSViewSet(viewsets.ModelViewSet):
    authentication_classes = [TokenAuthentication, SessionAuthentication]
    permission_classes = [DLMSRolePermission]
    def perform_create(self, serializer):
        obj = serializer.save()
        AuditLog.objects.create(user=self.request.user, action="CREATE",
                                object_type=obj.__class__.__name__, object_id=str(obj.pk))
    def perform_update(self, serializer):
        obj = serializer.save()
        AuditLog.objects.create(user=self.request.user, action="UPDATE",
                                object_type=obj.__class__.__name__, object_id=str(obj.pk))
    def perform_destroy(self, instance):
        AuditLog.objects.create(user=self.request.user, action="DELETE",
                                object_type=instance.__class__.__name__, object_id=str(instance.pk))
        instance.delete()

class PatientViewSet(DLMSViewSet):
    write_roles = ("ADMIN", "STAFF")
    serializer_class = PatientSerializer
    queryset = Patient.objects.all()
    def get_queryset(self):
        qs = super().get_queryset()
        role = "ADMIN" if self.request.user.is_superuser else self.request.user.role
        if role == "PATIENT":
            return qs.filter(linked_user=self.request.user)
        if role == "DOCTOR":
            return qs.filter(orders__doctor__linked_user=self.request.user).distinct()
        return qs

class DoctorViewSet(DLMSViewSet):
    write_roles = ("ADMIN", "STAFF")
    serializer_class = DoctorSerializer
    queryset = Doctor.objects.all()

class LaboratoryTestViewSet(DLMSViewSet):
    write_roles = ("ADMIN", "STAFF")
    serializer_class = LaboratoryTestSerializer
    queryset = LaboratoryTest.objects.filter(is_active=True)

class TestOrderViewSet(DLMSViewSet):
    write_roles = ("ADMIN", "STAFF", "DOCTOR")
    serializer_class = TestOrderSerializer
    queryset = TestOrder.objects.select_related("patient", "test", "doctor")
    def get_queryset(self):
        qs = super().get_queryset()
        role = "ADMIN" if self.request.user.is_superuser else self.request.user.role
        if role == "PATIENT":
            return qs.filter(patient__linked_user=self.request.user)
        if role == "DOCTOR":
            return qs.filter(doctor__linked_user=self.request.user)
        return qs

class DiagnosticReportViewSet(DLMSViewSet):
    write_roles = ("ADMIN", "STAFF", "DOCTOR")
    serializer_class = DiagnosticReportSerializer
    queryset = DiagnosticReport.objects.select_related("order", "order__patient", "order__test")
    def get_queryset(self):
        qs = super().get_queryset()
        role = "ADMIN" if self.request.user.is_superuser else self.request.user.role
        if role == "PATIENT":
            return qs.filter(order__patient__linked_user=self.request.user)
        if role == "DOCTOR":
            return qs.filter(order__doctor__linked_user=self.request.user)
        return qs
