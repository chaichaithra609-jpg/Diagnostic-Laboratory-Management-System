# DLMS Report Guide — implementation-grounded notes

> This guide describes the code included in this ZIP. Update screenshots, test results,
> student details and supervisor approval after running the project. Do not claim that
> an item is complete unless you verify it on your machine.

## 1. Introduction and problem formulation
The Diagnostic Laboratory Management System (DLMS) is an academic web application for
organising patient registrations, doctor records, laboratory test catalogues, test orders
and diagnostic report summaries. It demonstrates a common workflow in a diagnostic lab.

## 2. Regulatory, legal and privacy considerations
The project includes a basic privacy notice and terms-of-use page. The notice instructs
users to use fictional data and explains the demonstration purpose and basic deletion
approach. This is not a legal compliance certification. A real deployment would require
a qualified review of applicable Indian DPDP requirements and, where relevant, GDPR,
documented lawful basis/consent, data-subject request workflows, retention schedules,
processor agreements, breach response and security assessment. No real patient data
should be entered into this student prototype.

## 3. System architecture and design
- Front end: React 18 + Vite single-page interface in `frontend/`.
- Server-rendered interface: Django templates retained for the existing local workflow.
- Back end: Django 5.2 and Django REST Framework.
- Database: PostgreSQL 16 supported through `DATABASE_URL`; SQLite is the default local
  fallback until PostgreSQL is configured.
- Authentication: Django session authentication for templates and DRF token/session
  authentication for API requests.
- Access: Administrator, Staff, Doctor and Patient roles. API write actions are restricted
  by role. Patient and doctor list queries are filtered by linked records.

```mermaid
flowchart TD
  U[Administrator / Staff / Doctor / Patient] --> R[React 18 + Vite]
  U --> T[Django Template UI]
  R -->|HTTP JSON + Token| A[Django REST Framework API]
  T --> V[Django Views and Forms]
  A --> M[Django Models and Role Checks]
  V --> M
  M --> DB[(PostgreSQL 16 or SQLite fallback)]
```

## 4. Database schema and relational persistence
Main entities:
- User: Django authentication account with a DLMS role.
- Patient: patient profile, contact information, blood group, emergency contact and allergy notes.
- Doctor: doctor profile and optional linked user account.
- LaboratoryTest: test catalogue, sample type, description, price and active flag.
- TestOrder: links one patient and one laboratory test; may be assigned to a doctor.
- DiagnosticReport: one-to-one report for a test order.
- PrivacyConsent: basic versioned notice acceptance record model.
- AuditLog: records create/update/delete events performed through the REST API.

Relationships:
```mermaid
erDiagram
  USER ||--o| PATIENT : linked_to
  USER ||--o| DOCTOR : linked_to
  PATIENT ||--o{ TEST_ORDER : has
  DOCTOR ||--o{ TEST_ORDER : assigned
  LABORATORY_TEST ||--o{ TEST_ORDER : requested
  TEST_ORDER ||--o| DIAGNOSTIC_REPORT : produces
  USER ||--o{ AUDIT_LOG : performs
  USER ||--o{ PRIVACY_CONSENT : records
```

The Django ORM defines foreign keys and one-to-one relationships. Generate and apply
migrations using the commands in the README. Review the generated migration files before
submission.

## 5. User experience and page architecture
Django template pages: login, dashboard, patients, doctors, tests, orders, reports,
privacy notice and terms of use. The React app provides sign-in and navigation for
patients, doctors, tests, orders and reports. The React tables currently provide a
read-oriented interface; create/update workflows remain available in the Django template
forms and admin interface.

## 6. REST API documentation
Base path: `/api/v1/`. Obtain an API token using `POST /api/auth/token/` with JSON
`{"username":"...","password":"..."}`. Send `Authorization: Token <token>` on API calls.

| Endpoint | Methods | Purpose |
|---|---|---|
| `/api/v1/patients/` | GET, POST | Patient records |
| `/api/v1/doctors/` | GET, POST | Doctor directory |
| `/api/v1/tests/` | GET, POST | Active laboratory tests |
| `/api/v1/orders/` | GET, POST | Test orders |
| `/api/v1/reports/` | GET, POST | Diagnostic reports |

DRF routers also expose detail routes for retrieve, update and delete. API permissions
restrict write operations to Administrator/Staff for patient, doctor and test records,
and Administrator/Staff/Doctor for orders and reports. Verify role behaviour using
separate test accounts before claiming test completion.

## 7. Cybersecurity and production hardening
Implemented in code: Django CSRF middleware, password validators, authenticated API
endpoints, role-based write restrictions, role-filtered patient/order/report queries,
basic API audit events, configurable secret key/debug/allowed hosts, and production
cookie/HTTPS/security-header settings when `DJANGO_DEBUG=0`.

Not implemented or not independently audited: formal OWASP penetration testing,
rate limiting, MFA, full audit coverage of every template/admin action, encrypted
database backups, managed secrets, detailed data export/erasure workflows, a formal
retention engine, security monitoring, clinical validation and production deployment.
Do not state that the system is OWASP-certified or fully DPDP/GDPR compliant.

## 8. Conclusion, challenges and future roadmap
The prototype demonstrates core diagnostic-lab data workflows and role-based access.
Future work may include fuller React CRUD screens, automated test coverage, deployment
automation, stronger audit coverage, data-retention tooling and independent security
and legal review.

## Appendix checklist
- `laboratory/models.py`: data models
- `laboratory/serializers.py`: API serializers
- `laboratory/api_views.py`: API viewsets
- `laboratory/api_urls.py`: API routes
- `laboratory/views.py`: Django template views
- `frontend/src/`: React source
- PostgreSQL connection example: `.env.example` and `docker-compose.yml`
