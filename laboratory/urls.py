from django.contrib.auth.views import LogoutView
from django.urls import path
from .views import (DLMSLoginView, dashboard, patient_list, patient_add, doctor_list, doctor_add,
                    test_list, test_add, order_list, order_add, report_list, report_add, privacy_notice, terms_of_use, accept_privacy_notice)

urlpatterns = [
    path("login/", DLMSLoginView.as_view(), name="login"),
    path("privacy/", privacy_notice, name="privacy"),
    path("privacy/accept/", accept_privacy_notice, name="privacy_accept"),
    path("terms/", terms_of_use, name="terms"),
    path("logout/", LogoutView.as_view(), name="logout"),
    path("", dashboard, name="dashboard"),
    path("patients/", patient_list, name="patients"),
    path("patients/add/", patient_add, name="patient_add"),
    path("doctors/", doctor_list, name="doctors"),
    path("doctors/add/", doctor_add, name="doctor_add"),
    path("tests/", test_list, name="tests"),
    path("tests/add/", test_add, name="test_add"),
    path("orders/", order_list, name="orders"),
    path("orders/add/", order_add, name="order_add"),
    path("reports/", report_list, name="reports"),
    path("reports/add/", report_add, name="report_add"),
]
