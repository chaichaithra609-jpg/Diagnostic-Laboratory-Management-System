from rest_framework.routers import DefaultRouter
from .api_views import (PatientViewSet, DoctorViewSet, LaboratoryTestViewSet,
                        TestOrderViewSet, DiagnosticReportViewSet)
router = DefaultRouter()
router.register("patients", PatientViewSet)
router.register("doctors", DoctorViewSet)
router.register("tests", LaboratoryTestViewSet)
router.register("orders", TestOrderViewSet)
router.register("reports", DiagnosticReportViewSet)
urlpatterns = router.urls
