# 💊 MedOnTime — Medicine Tracking & Pharmacy Desk

> **Make the next dose easier to remember.** MedOnT brings a patient’s medicine schedule and a pharmacy’s dispensing workflow into one simple local web app.

MedOnT is a Django project with two portals:

- **Patient portal:** review prescriptions, see today’s scheduled doses, mark doses as taken or skipped, and look back at intake history.
- **Pharmacy portal:** maintain a store profile, enter patient-linked prescriptions, build dose schedules, and review dispensing history.

> [!IMPORTANT]
> MedOnT is a record-keeping and tracking tool—not medical advice, a diagnosis tool, or a replacement for a doctor or pharmacist. Always follow the instructions from a qualified healthcare professional.

---

## ✨ What you can do

### For patients

- Create an account and maintain basic profile details.
- View scheduled medicines and dose times on a daily dashboard.
- Mark a scheduled dose as **taken** or **skipped**.
- Review past intake entries.
- Browse medicine records by body category.
- See prescription details, including dosage, instructions, prescriber, and dispensing pharmacy when available.

### For pharmacies

- Create a pharmacy account and complete the store profile.
- Record a patient using a phone number and name.
- Add one or more medicines to a dispense entry.
- Enter dosage, frequency, duration, and a category for each medicine.
- Associate a doctor with the entry when provided.
- Review recent dispense activity and update the store profile.

### Built-in project features

- Separate patient and pharmacy workflows.
- Django authentication, sessions, forms, and password validation.
- SQLite database for local development.
- Database migrations for project data models.
- Custom templates for the landing page, portals, and common error pages.
- Responsive UI assets using Tailwind CSS and Lucide icons from CDNs.

---

## 🧰 Technologies

| Area | Technology |
| --- | --- |
| Backend | Python, Django (project settings indicate Django 6.1.4) |
| Database | SQLite (`db.sqlite3`) |
| Front end | Django Templates, HTML, Tailwind CSS via CDN |
| Icons | Lucide via CDN |
| Typography | Google Fonts via CDN |
| Authentication | Django built-in `User` and session authentication |
| Apps | `patients`, `pharmacy`, and Django’s built-in admin/auth apps |

**Network note:** Tailwind, Lucide, and Google Fonts are loaded from external CDNs in the templates, so the interface may look different or lose those assets without an internet connection.

---

## 🚀 Installation (Windows / PowerShell)

### 1. Prerequisites

- Python **3.14** (the current project environment uses Python 3.14).
- PowerShell and a terminal opened in the project folder.
- Internet access for package installation and the UI CDN assets.

Check Python:

```powershell
py --version
```

### 2. Open the project folder

```powershell
cd D:\MyProjects\MedicineProject
```

### 3. Create and activate a virtual environment

```powershell
py -3.14 -m venv .venv
.\.venv\Scripts\Activate.ps1
```

If PowerShell blocks activation because of the execution policy, either use a permitted policy for your account or skip activation and call the environment’s Python directly as shown in the alternative below.

### 4. Install dependencies

Install the pinned packages listed in `requirements.txt`:

```powershell
python -m pip install --upgrade pip
python -m pip install -r requirements.txt
```

**Without activating the environment**, use:

```powershell
.\.venv\Scripts\python.exe -m pip install --upgrade pip
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

### 5. Prepare the database

```powershell
python manage.py migrate
```

This applies the Django and MedOnT migrations. The project includes `db.sqlite3`; if you want a clean local database, back up any data first, then remove or rename that file and run migrations again.

### 6. (Optional) Create an administrator account

```powershell
python manage.py createsuperuser
```

The administration site is available at `/admin/`. Patient models are registered in the admin; pharmacy models are not currently registered there.

### 7. Start the development server

```powershell
python manage.py runserver
```

Open **http://127.0.0.1:8000/** in a browser. Stop the local server with **Ctrl+C**.

### 8. Check the project

```powershell
python manage.py check
python manage.py test
```

The app checks should run, but the two app test files are currently placeholders; there are no substantive automated feature tests yet.

---

## 🧭 Quick start / usage

### Patient journey

1. Open the home page and choose the patient registration or login option.
2. Register with a name, username, 10-digit phone number, and matching password fields.
3. Sign in and open the dashboard to review today’s scheduled doses.
4. Use the dose actions to mark a dose **taken** or **skipped**. The app records the status for the current local date configured by Django.
5. Open medicine details, categories, history, or profile from the patient navigation.

A patient needs a medicine record and schedule to appear on the dashboard. These are normally entered through the pharmacy dispense flow.

### Pharmacy journey

1. Open `/pharmacy/register/` and create an account with the store name, phone, and password.
2. Complete the required pharmacy/store profile.
3. Open the dispense desk at `/pharmacy/dispense/`.
4. Enter the patient phone number and, where available, their name. Add medicine rows with dosage, frequency, duration, and category; add a doctor when applicable.
5. Save the dispense entry. The app creates or reuses the patient and medicine/category records, creates medicine schedules, and adds a dispensing-history entry.
6. Use `/pharmacy/history/` and `/pharmacy/profile/` to review activity or update store details.

### Frequency and duration input

The dispense logic recognizes these frequency formats:

- `1-0-1`: morning and night (08:00 and 20:00).
- Words such as `morning`, `afternoon`, `evening`, or `night` (recognized words can create the matching schedule times).
- A time such as `08:30` or `8:30 PM`.
- If it cannot parse the value, the current code falls back to **09:00**.

Duration uses the first number found in the value. Weeks are converted to 7 days, months to 30 days, years to 365 days; otherwise the number is treated as days. Confirm entries against the actual prescription—these conversions are implementation behavior, not clinical guidance.

---

## 🗺️ Main pages

| Page | URL | Purpose |
| --- | --- | --- |
| Home | `/` | Landing page and portal entry points |
| Patient registration | `/register/` | Create a patient account |
| Patient login | `/login/` | Patient portal login (also accepts pharmacy users in current code) |
| Patient dashboard | `/dashboard/` | View today’s medicine schedules and dose status |
| Patient history | `/medicine-history/` | Review recorded intake statuses |
| Patient profile | `/profile/` | Update patient details |
| Pharmacy registration | `/pharmacy/register/` | Create a pharmacy account |
| Pharmacy login | `/pharmacy/login/` | Pharmacy portal login |
| Pharmacy dispense desk | `/pharmacy/dispense/` | Enter patient-linked prescriptions |
| Pharmacy history | `/pharmacy/history/` | Review dispensing history |
| Pharmacy profile | `/pharmacy/profile/` | Update store information |
| Django admin | `/admin/` | Administrative tools for registered models |

---

## 📚 Detailed documentation

Want the full map before stepping inside? The [documentation hub](docs/README.md) links to focused guides:

- [Purpose, users & scope](docs/purpose-and-scope.md) — why the system exists and its boundaries.
- [Architecture & data model](docs/architecture.md) — app structure, relationships, and request flows.
- [Algorithms & business rules](docs/algorithms.md) — how schedules, duration, and dose status are processed.
- [User guide](docs/user-guide.md) — operating steps for patients, pharmacy staff, and administrators.
- [Technology & patterns](docs/technology-and-patterns.md) — stack, design choices, and implementation patterns.
- [Operations & safety](docs/operations.md) — setup, troubleshooting, and privacy precautions.
- [Limitations & roadmap](docs/limitations-and-roadmap.md) — known gaps and recommended next steps.

---

## 🏗️ Project structure

```text
medicine_system/   Django settings, root URLs, ASGI/WSGI entry points
patients/          Patient profiles, medicine records, schedules, intake history
pharmacy/          Pharmacy profiles, doctors, and dispense history
templates/         Shared landing and error pages
db.sqlite3         Local SQLite database (may contain local/private data)
manage.py          Django management commands
```

### Data model at a glance

- A Django user may be linked to a `PatientProfile` or a `PharmacyProfile`.
- A patient’s `MedicineRecord` connects a patient to a medicine, optional category, doctor, and pharmacy.
- Each medicine record can have multiple `MedicineSchedule` entries.
- `MedicineIntakeLog` tracks a schedule’s status for a date. A database constraint prevents duplicate daily logs for the same schedule.
- `DispenseHistory` records the pharmacy, patient, optional doctor, and dispense time.

---

## 📸 Screenshots

Screenshots are not included yet. Capture the screens locally with fictional demo data, then follow the [screenshot capture guide](docs/screenshots/README.md). Never publish real names, phone numbers, prescriptions, or other private health information.

### Landing page

> 🖼️ **Screenshot placeholder — landing page**  
> Add image: `docs/screenshots/landing-page.png` (see the capture guide).

### Patient dashboard

> 🖼️ **Screenshot placeholder — patient dashboard**  
> Add image: `docs/screenshots/patient-dashboard.png` (see the capture guide).

### Pharmacy dispense desk

> 🖼️ **Screenshot placeholder — pharmacy dispense desk**  
> Add image: `docs/screenshots/pharmacy-dispense.png` (see the capture guide).

After adding an image, replace its placeholder with Markdown image syntax and descriptive alt text, for example: `![Patient dashboard showing fictional scheduled doses](docs/screenshots/patient-dashboard.png)`.

---

## 🛠️ Common problems & solutions

| Problem | What to check / try |
| --- | --- |
| `python` or `py` is not recognized | Install Python and enable the launcher/PATH option, then reopen PowerShell. Confirm with `py --version`. |
| Django module not found | Activate `.venv`, then install Django in that same environment. Confirm with `python -m django --version`. |
| PowerShell refuses to activate `.venv` | Use the environment’s Python executable directly, or follow your organization’s approved PowerShell execution-policy guidance. |
| `no such table` after starting the app | Run `python manage.py migrate` from the directory containing `manage.py`. |
| Browser cannot connect | Keep `runserver` running and open `http://127.0.0.1:8000/`. Check the terminal for startup errors. |
| Front-end styling or icons are missing | Check the internet connection; the templates load these assets from CDNs. |
| A medicine does not appear on today’s dashboard | Confirm that the record has a schedule and that today falls between its start and end dates. See known limitations below for blank end dates. |
| Pharmacy user is redirected away from the dispense desk | Confirm the pharmacy profile setup was completed after registration. |
| Login page or redirect behaves unexpectedly | See the known limitations below. Authentication redirects need a code fix before relying on them. |
| Dose action does not update | Use the page’s form action with a normal browser session and ensure cookies are enabled. Dose changes are submitted with a POST request. |

---

## ⚠️ Known limitations to address

These notes describe the current code, not intended behavior. Review them before using real or sensitive data.

1. **Authentication redirect names need attention.** The patient dashboard refers to a login URL name that is not defined in the patient URL configuration. Pharmacy views also use Django’s default login redirect, while no `/accounts/login/` route is configured. Anonymous visitors may encounter a redirect-resolution error instead of a login page.
2. **Existing pharmacy-created patient profiles and patient self-registration conflict.** The registration form rejects a phone number already on a patient profile, even though the view has code intended to attach a user to that existing profile.
3. **Continuous medicine records may be omitted from the dashboard.** The dashboard filters for an end date on or after today, so records with a blank end date are not included even though the details view can present them as continuous.
4. **No actual reminder delivery exists.** The dashboard labels pending doses as reminders, but there are no push, SMS, or email notifications.
5. **The phone lookup endpoint is not role-restricted.** It requires a login but currently does not verify that the signed-in user is a pharmacy account. Restrict it before using with personal data.
6. **Phone validation differs between workflows.** Patient forms require exactly 10 digits; pharmacy dispense input does not apply the same server-side validation.
7. **Doctor names are reused globally.** Doctor lookup is by name rather than by pharmacy, which can associate an entry with an existing same-named doctor.
8. **Recent history wording may be misleading.** The desk shows the latest ten entries for a pharmacy, not necessarily entries from today.
9. **Automated tests are missing.** The app test modules contain only Django’s starter placeholder.

---

## 🔐 Security, privacy & production readiness

**This repository is configured for local development only. Do not deploy it publicly as-is.** Before any deployment:

- Replace the committed development `SECRET_KEY` and load a new secret from environment configuration.
- Set `DEBUG = False` and configure `ALLOWED_HOSTS` to the actual host names.
- Review Django’s deployment checklist, HTTPS, secure cookies, CSRF, logging, backups, and database access controls.
- Restrict and test access to patient lookup, prescription, profile, and history data. Use least privilege and avoid exposing health information in logs or screenshots.
- Replace SQLite with a managed production database where appropriate, and establish encrypted backups and a retention policy.
- Add tests for authentication, permissions, patient data isolation, prescription entry, schedule parsing, and intake status changes.
- Review applicable health-data and privacy requirements with a qualified professional for the jurisdictions where the app will be used.

The project currently uses `DEBUG = True`, a development-style secret in settings, `ALLOWED_HOSTS = ['*']`, and SQLite. These defaults are unsuitable for production.

---

## 🧪 Development notes

Useful commands from the project root:

```powershell
python manage.py check
python manage.py makemigrations
python manage.py migrate
python manage.py test
python manage.py runserver
```

When changing models, create and review migrations before applying them. Do not commit a database containing real patient data. The pinned environment packages are listed in `requirements.txt`; update and test this manifest when dependencies change.

---

## 🤝 Next improvements

A practical order for making the project more reliable:

1. Fix and test patient/pharmacy authentication redirects and role checks.
2. Add server-side validation for pharmacy-entered phone numbers and prescription fields.
3. Correct dashboard handling of ongoing medicines with no end date.
4. Add automated tests, especially for patient data access boundaries.
5. Move secrets and environment-specific settings out of source code.
6. Add a maintained dependency manifest and deployment configuration.
7. Consider reminders only after designing safe, consent-based notification behavior.

---

## 📄 License

No license file is currently included. Ask the project owner before redistributing or reusing this project.
