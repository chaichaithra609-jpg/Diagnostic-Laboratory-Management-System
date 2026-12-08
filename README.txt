# DLMS — Diagnostic Laboratory Management System

Academic demonstration project with Django, Django REST Framework, React 18 + Vite,
role-based access and PostgreSQL 16 support.

## Included
- Administrator, Staff, Doctor and Patient accounts
- Patient records with blood group, emergency contact name/number and allergy notes
- Doctor directory, laboratory test catalogue, test orders and diagnostic reports
- Django template interface plus a React/Vite interface
- DRF API endpoints with token authentication and role-based write permissions
- PostgreSQL 16 configuration through `DATABASE_URL`; SQLite fallback for first-time local setup
- Basic privacy notice, terms page, API activity log model and report documentation
- Fictional seed data: 20 patients, 5 doctors and 20 laboratory tests

**Important:** Use only fictional data. This is an educational prototype, not a certified
clinical system. The included privacy pages and controls do not establish DPDP/GDPR
compliance or production readiness. See `docs/REPORT_GUIDE.md` for an accurate feature
and limitation list.

## A. Backend setup on Windows

Open PowerShell in the folder containing `manage.py`.

### 1. Create and activate a virtual environment
```powershell
py -m venv venv
venv\Scripts\activate
```

### 2. Install Python packages
```powershell
pip install -r requirements.txt
```

### 3. Choose a database

**Option 1 — SQLite (quick local testing):** Do not set `DATABASE_URL`. Django uses
`db.sqlite3` automatically.

**Option 2 — PostgreSQL 16:** Install PostgreSQL 16, create a database and user, then
set the connection string in the same PowerShell terminal:
```powershell
$env:DATABASE_URL="postgresql://dlms_user:YOUR_PASSWORD@localhost:5432/dlms_db"
```

Or, if Docker Desktop is installed, start the included PostgreSQL 16 service:
```powershell
docker compose up -d
$env:DATABASE_URL="postgresql://dlms_user:change_this_password@localhost:5432/dlms_db"
```
Change the sample password before using this beyond a local demonstration.

### 4. Create database tables and administrator
```powershell
py manage.py makemigrations laboratory
py manage.py migrate
py manage.py createsuperuser
```
For the administrator login, choose the username and password you will remember.
A Django superuser is treated as Administrator in DLMS.

### 5. Add sample records
```powershell
py manage.py create_sample_data
```
This creates fictional records only: 20 patients, 5 doctors and 20 tests. It does not
create doctor, patient or staff login accounts.

### 6. Start Django
```powershell
py manage.py runserver
```
Open:
- Template application: http://127.0.0.1:8000/
- Django admin: http://127.0.0.1:8000/admin/
- API root: http://127.0.0.1:8000/api/v1/
- Privacy notice: http://127.0.0.1:8000/privacy/
- Terms: http://127.0.0.1:8000/terms/

## B. React frontend setup

Keep Django running. Open a second VS Code terminal:
```powershell
cd frontend
npm install
npm run dev
```
Open http://localhost:5173/. Sign in with the same Django username and password.
The React interface uses the DRF token endpoint and provides navigation for patient,
doctor, test, order and report data. The existing Django template forms/admin remain
available for create/update operations.

## C. Create Doctor, Patient and Staff accounts
1. Sign in to Django admin at `/admin/` using the superuser.
2. Open Users and add an account.
3. Set the account's DLMS role to Doctor, Patient or Staff.
4. Create a matching Doctor or Patient record and link its `Linked user` field.
5. Sign out and test with the relevant account.

## D. API quick test
Get a token:
```powershell
Invoke-RestMethod -Method Post -Uri http://127.0.0.1:8000/api/auth/token/ -ContentType "application/json" -Body '{"username":"YOUR_USERNAME","password":"YOUR_PASSWORD"}'
```
Use the returned token:
```powershell
$headers = @{ Authorization = "Token YOUR_TOKEN" }
Invoke-RestMethod -Uri http://127.0.0.1:8000/api/v1/patients/ -Headers $headers
```

## E. Before submission
- Run `py manage.py check`.
- Run `py manage.py test` (add project-specific tests before claiming full test coverage).
- Test each role using separate accounts and record screenshots of the actual results.
- Confirm PostgreSQL is selected if your lecturer requires PostgreSQL; SQLite fallback alone
  does not satisfy a PostgreSQL implementation requirement.
- Fill report front matter, student/supervisor details and screenshots yourself.
- Review `docs/REPORT_GUIDE.md` and accurately describe any remaining limitations.
