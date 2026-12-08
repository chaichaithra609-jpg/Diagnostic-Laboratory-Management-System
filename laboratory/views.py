from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.views import LoginView
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse_lazy
from django.db.models import Q
from .forms import RoleLoginForm, PatientForm, DoctorForm, TestForm, TestOrderForm, ReportForm
from .models import Patient, Doctor, LaboratoryTest, TestOrder, DiagnosticReport, PrivacyConsent
from .decorators import roles_required

class DLMSLoginView(LoginView):
    template_name = "laboratory/login.html"
    authentication_form = RoleLoginForm
    redirect_authenticated_user = True

@login_required
def dashboard(request):
    role = "ADMIN" if request.user.is_superuser else request.user.role
    if role == "PATIENT":
        patient_count = Patient.objects.filter(linked_user=request.user).count()
        order_count = TestOrder.objects.filter(patient__linked_user=request.user).count()
    elif role == "DOCTOR":
        patient_count = Patient.objects.filter(orders__doctor__linked_user=request.user).distinct().count()
        order_count = TestOrder.objects.filter(doctor__linked_user=request.user).count()
    else:
        patient_count = Patient.objects.count()
        order_count = TestOrder.objects.count()
    context = {
        "role": role,
        "patient_count": patient_count,
        "doctor_count": Doctor.objects.count() if role in ("ADMIN", "STAFF") else 0,
        "test_count": LaboratoryTest.objects.filter(is_active=True).count(),
        "order_count": order_count,
    }
    return render(request, "laboratory/dashboard.html", context)

@login_required
def patient_list(request):
    role = "ADMIN" if request.user.is_superuser else request.user.role
    if role == "PATIENT":
        patients = Patient.objects.filter(linked_user=request.user)
    elif role == "DOCTOR":
        patients = Patient.objects.filter(orders__doctor__linked_user=request.user).distinct()
    else:
        patients = Patient.objects.all()
    return render(request, "laboratory/patients.html", {"patients": patients})

@roles_required("ADMIN", "STAFF")
def patient_add(request):
    form = PatientForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Patient saved successfully.")
        return redirect("patients")
    return render(request, "laboratory/form.html", {"form": form, "heading": "Add patient"})

@login_required
def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, "laboratory/doctors.html", {"doctors": doctors})

@roles_required("ADMIN", "STAFF")
def doctor_add(request):
    form = DoctorForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Doctor saved successfully.")
        return redirect("doctors")
    return render(request, "laboratory/form.html", {"form": form, "heading": "Add doctor"})

@login_required
def test_list(request):
    tests = LaboratoryTest.objects.filter(is_active=True)
    return render(request, "laboratory/tests.html", {"tests": tests})

@roles_required("ADMIN", "STAFF")
def test_add(request):
    form = TestForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Laboratory test saved.")
        return redirect("tests")
    return render(request, "laboratory/form.html", {"form": form, "heading": "Add laboratory test"})

@login_required
def order_list(request):
    role = "ADMIN" if request.user.is_superuser else request.user.role
    orders = TestOrder.objects.select_related("patient", "test", "doctor")
    if role == "PATIENT":
        orders = orders.filter(patient__linked_user=request.user)
    elif role == "DOCTOR":
        orders = orders.filter(doctor__linked_user=request.user)
    return render(request, "laboratory/orders.html", {"orders": orders})

@roles_required("ADMIN", "STAFF", "DOCTOR")
def order_add(request):
    form = TestOrderForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Test order created.")
        return redirect("orders")
    return render(request, "laboratory/form.html", {"form": form, "heading": "Create test order"})

@login_required
def report_list(request):
    role = "ADMIN" if request.user.is_superuser else request.user.role
    reports = DiagnosticReport.objects.select_related("order", "order__patient", "order__test")
    if role == "PATIENT":
        reports = reports.filter(order__patient__linked_user=request.user)
    elif role == "DOCTOR":
        reports = reports.filter(order__doctor__linked_user=request.user)
    return render(request, "laboratory/reports.html", {"reports": reports})

@roles_required("ADMIN", "STAFF", "DOCTOR")
def report_add(request):
    form = ReportForm(request.POST or None)
    if form.is_valid():
        report = form.save(commit=False)
        report.prepared_by = request.user
        report.save()
        report.order.status = TestOrder.Status.COMPLETED
        report.order.save(update_fields=["status"])
        messages.success(request, "Diagnostic report saved.")
        return redirect("reports")
    return render(request, "laboratory/form.html", {"form": form, "heading": "Add diagnostic report"})


def privacy_notice(request):
    return render(request, "laboratory/privacy.html")

def terms_of_use(request):
    return render(request, "laboratory/terms.html")


@login_required
def accept_privacy_notice(request):
    if request.method == "POST":
        PrivacyConsent.objects.create(user=request.user, notice_version="1.0", accepted=True)
        messages.success(request, "Privacy notice acceptance recorded for this demo.")
    return redirect("privacy")
