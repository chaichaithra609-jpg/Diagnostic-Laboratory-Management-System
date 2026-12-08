# Manual testing checklist

Use fictional data and separate accounts. Record screenshots only after each test actually passes.

## Administrator
- [ ] Login succeeds with the Administrator role.
- [ ] Dashboard, all patients, doctors, tests, orders and reports display.
- [ ] Patient and doctor creation forms work.
- [ ] Test creation, order creation and report creation work.
- [ ] Django admin opens.

## Staff
- [ ] Login succeeds with Staff role.
- [ ] Can register patients, add doctors and tests, create orders and reports.
- [ ] Cannot access pages outside the intended staff workflow.

## Doctor
- [ ] Login succeeds with Doctor role.
- [ ] Patient, order and report lists show only records assigned to that doctor.
- [ ] Can create orders and diagnostic reports.
- [ ] Cannot create patients, doctors or laboratory tests.

## Patient
- [ ] Login succeeds with Patient role.
- [ ] Sees only the linked patient profile, orders and reports.
- [ ] Cannot open staff-only create pages.
- [ ] Cannot write to patient, doctor or test API endpoints.

## API and database
- [ ] Token endpoint returns a token for valid credentials.
- [ ] Unauthenticated API requests return 401.
- [ ] Patient and doctor filtering is correct.
- [ ] PostgreSQL is active when DATABASE_URL points to PostgreSQL.
- [ ] `py manage.py check` completes without errors.
- [ ] `npm run build` completes without errors in `frontend/`.

Do not tick a box based only on the source code. Verify it by running the application.
