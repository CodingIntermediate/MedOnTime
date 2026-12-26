# 🚦 Operations & safety guide

> **Run locally. Learn the workflow. Keep private data out of the blast radius.** The repository is configured for development, not public deployment.

## Local setup on Windows PowerShell

Run commands from the folder containing `manage.py`.

1. Confirm Python is installed (`py --version`). The root README documents Python 3.14 and Django 6.1.4 as the expected environment; verify actual versions for your setup.
2. Create and activate a virtual environment:

   ```powershell
   py -3.14 -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```

3. Install the pinned project dependencies from `requirements.txt`:

   ```powershell
   python -m pip install --upgrade pip
   python -m pip install -r requirements.txt
   ```

4. Apply migrations and optionally create an administrator:

   ```powershell
   python manage.py migrate
   python manage.py createsuperuser
   ```

5. Start the local development server:

   ```powershell
   python manage.py runserver
   ```

6. Open `http://127.0.0.1:8000/`. Stop the server with **Ctrl+C**.
7. Check configuration and tests:

   ```powershell
   python manage.py check
   python manage.py test
   ```

The current app test modules are placeholders, so a successful test command is not evidence of comprehensive behavior or security coverage.

## Routine operation

- Start the server from the project root.
- Patient users enter through `/register/` or `/login/`; pharmacy staff enter through `/pharmacy/register/` or `/pharmacy/login/`.
- Pharmacy staff complete the store profile before using `/pharmacy/dispense/`.
- Patients review schedules on `/dashboard/`, update status through the page’s POST actions, and inspect `/medicine-history/`.
- Use `/admin/` only with an authorized superuser account.
- Confirm all prescription details against their source. The application does not assess clinical suitability.

See [User guide](user-guide.md) for role-specific instructions and [Algorithms & business rules](algorithms.md) for schedule interpretation.

## 🧯 Common troubleshooting

| Symptom | Check |
| --- | --- |
| Python/Django command not found | Activate the intended virtual environment and check `python --version` and `python -m django --version`. |
| Missing database table | Run `python manage.py migrate` from the project root. |
| Browser cannot connect | Confirm `runserver` is still running and use `http://127.0.0.1:8000/`. |
| Styling/icons/fonts missing | Templates may fetch assets from external CDNs; check network access. |
| Pharmacy desk redirects to profile | Complete the required pharmacy profile first. |
| Login redirect error | Authentication route names/defaults are a known limitation; do not assume protected flows are functioning correctly. |
| Medicine absent from dashboard | Check patient association, schedule, date range, and whether `end_date` is blank. |

## 🔐 Privacy and security rules

- Use fictional sample records for development, demonstrations, screenshots, and tests.
- Do not commit, upload, or share a database with personal or health information. Back up before replacing the existing local database; it may contain local data.
- Do not put secrets, passwords, real phone numbers, or health details in issues, screenshots, source control, or terminal logs.
- Sign out of shared machines and restrict local file access.
- The project currently uses `DEBUG = True`, wildcard `ALLOWED_HOSTS`, a development-style secret in settings, and SQLite. **Do not expose it to the public internet or use it as a production health-record service.**
- Before any deployment, obtain security and privacy review; configure production secrets, hosts, HTTPS, secure cookies, database access, backups, logging, retention, incident response, and relevant legal/regulatory controls.

## 🧹 Database reset caution

The repository includes `db.sqlite3`, which may hold user-created data. Never delete or overwrite it without confirming its contents are disposable and making a safe backup. For a clean development database, preserve the original separately, then create a new local database and run migrations.
