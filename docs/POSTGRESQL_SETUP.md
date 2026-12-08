# PostgreSQL 16 setup

1. Install PostgreSQL 16 or start the included Docker Compose service.
2. Create a database and login role, or use the sample local Docker credentials.
3. Set `DATABASE_URL` in the PowerShell terminal before starting Django.
4. Run `py manage.py makemigrations laboratory` and `py manage.py migrate`.
5. Confirm PostgreSQL is active with `py manage.py dbshell` and `SELECT version();`.

The project uses SQLite only when `DATABASE_URL` is not set. If the course requires
PostgreSQL, use PostgreSQL and capture proof of the server version for the report.
