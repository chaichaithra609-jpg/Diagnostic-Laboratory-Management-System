from rest_framework import serializers
from .models import Patient, Doctor, LaboratoryTest, TestOrder, DiagnosticReport

class PatientSerializer(serializers.ModelSerializer):
    class Meta:
        model = Patient
        fields = "__all__"

class DoctorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Doctor
        fields = "__all__"

class LaboratoryTestSerializer(serializers.ModelSerializer):
    class Meta:
        model = LaboratoryTest
        fields = "__all__"

class TestOrderSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source="patient.full_name", read_only=True)
    test_name = serializers.CharField(source="test.name", read_only=True)
    doctor_name = serializers.CharField(source="doctor.full_name", read_only=True)
    class Meta:
        model = TestOrder
        fields = "__all__"

class DiagnosticReportSerializer(serializers.ModelSerializer):
    patient_name = serializers.CharField(source="order.patient.full_name", read_only=True)
    test_name = serializers.CharField(source="order.test.name", read_only=True)
    class Meta:
        model = DiagnosticReport
        fields = "__all__"
