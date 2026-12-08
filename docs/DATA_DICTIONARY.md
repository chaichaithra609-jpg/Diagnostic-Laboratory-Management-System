# DLMS data dictionary

| Model | Important fields | Relationship / purpose |
|---|---|---|
| User | username, password hash, role | Authentication and role |
| Patient | full_name, age, gender, phone, email, address, blood_group, emergency_contact_name, emergency_contact_number, allergies, registered_on | Patient profile; optional one-to-one linked user |
| Doctor | full_name, specialization, phone, email | Doctor directory; optional one-to-one linked user |
| LaboratoryTest | name, description, price, sample_type, is_active | Test catalogue |
| TestOrder | patient, test, doctor, ordered_on, status, notes | Foreign keys to patient, test and optional doctor |
| DiagnosticReport | order, result_summary, remarks, prepared_by, created_on | One-to-one with test order |
| PrivacyConsent | user, notice_version, accepted, recorded_at | Basic record of acknowledgement of the demo privacy notice |
| AuditLog | user, action, object_type, object_id, created_at, ip_address | Basic create/update/delete log for API write operations |

The Django ORM is the source of truth for the physical schema. After running
`makemigrations` and `migrate`, PostgreSQL tables are created with foreign-key and
one-to-one constraints. Do not manually edit the database schema behind Django's ORM.
