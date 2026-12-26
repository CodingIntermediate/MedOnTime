# 🏗️ Architecture & project structure

> **A request enters, finds its domain, touches the data, and returns as a page.** MedOnT follows Django’s conventional server-rendered architecture.

## System shape

```mermaid
flowchart TD
    Browser[Patient / Pharmacy staff / Admin browser] --> Routes[Root URL router]
    Routes --> PatientApp[patients app: URLs, views, forms]
    Routes --> PharmacyApp[pharmacy app: URLs, views, forms]
    PatientApp --> ORM[Django ORM and models]
    PharmacyApp --> ORM
    ORM --> DB[(SQLite: db.sqlite3)]
    PatientApp --> Templates[Django templates]
    PharmacyApp --> Templates
    Templates --> Browser
    Admin[Django admin] --> ORM
```

Root routing mounts patient pages at `/`, pharmacy routes at `/pharmacy/`, and Django admin at `/admin/`. Request handlers are function-based Django views. Templates render server-side HTML; selected front-end assets are loaded from external CDNs.

## Repository map

```text
medicine_system/       Project settings, root routes, ASGI/WSGI entry points
patients/              Patient profiles, medicines, schedules, intake logs, views and templates
pharmacy/              Pharmacy profiles, doctor records, dispense history and workflows
templates/              Shared landing and custom HTTP error pages
db.sqlite3             Local SQLite database; may contain private local data
manage.py               Django management command entry point
README.md               Project overview and quick setup
docs/                   Detailed project and user documentation
```

Each app also contains `migrations/`, which versions schema changes. Static patient styling is under `patients/static/patients/`.

## Domain model

```mermaid
erDiagram
    USER ||--o| PATIENT_PROFILE : links
    USER ||--o| PHARMACY_PROFILE : links
    PATIENT_PROFILE ||--o{ MEDICINE_RECORD : has
    MEDICINE ||--o{ MEDICINE_RECORD : describes
    BODY_CATEGORY o|--o{ MEDICINE_RECORD : groups
    PHARMACY_PROFILE o|--o{ MEDICINE_RECORD : dispenses
    DOCTOR o|--o{ MEDICINE_RECORD : prescribes
    MEDICINE_RECORD ||--o{ MEDICINE_SCHEDULE : schedules
    MEDICINE_SCHEDULE ||--o{ MEDICINE_INTAKE_LOG : tracks
    PHARMACY_PROFILE ||--o{ DISPENSE_HISTORY : records
    PATIENT_PROFILE ||--o{ DISPENSE_HISTORY : appears_in
    DOCTOR o|--o{ DISPENSE_HISTORY : associated
```

### Main entities

- `PatientProfile`: optional link to a Django user, full name, unique phone, and optional birth date.
- `PharmacyProfile`: linked pharmacy account, store identity/contact, profile fields, and completion flag.
- `Medicine` and `BodyCategory`: globally unique names with descriptive text.
- `MedicineRecord`: patient-linked medicine, optional category/doctor/pharmacy, dosage/instructions, and date range.
- `MedicineSchedule`: one scheduled time associated with a medicine record.
- `MedicineIntakeLog`: status for a schedule on a date; a database constraint allows at most one row per schedule/date.
- `Doctor`: name, optional contact/specialization, and optional pharmacy association.
- `DispenseHistory`: timestamped link between a pharmacy, patient, and optional doctor.

## Request and data flows

### Patient status flow

`Browser POST → patients URL → ownership and status validation → get-or-create daily log → redirect → dashboard renders status`

### Pharmacy dispense flow

`Browser POST → pharmacy URL → completed-profile gate → database transaction → patient/doctor/medicine/category/record/schedule creation → dispense history → redirect`

### Authentication model

Both user journeys use Django’s built-in `User` and session authentication. Patient and pharmacy identity is inferred through related profile records rather than a single explicit role field. This is a simple prototype design; every route and data endpoint still needs role-specific authorization checks.

## Architectural boundaries

- `medicine_system` configures Django and connects top-level routes.
- `patients` owns the patient-facing medicine tracking domain.
- `pharmacy` owns pharmacy registration/profile/dispense workflows, while it references patient-domain models for shared records.
- Django’s ORM and migrations are the persistence boundary.
- Templates are the presentation boundary; the app is not a separate API + SPA architecture.

For implementation gaps in access control, data scoping, or reliability, see [Limitations & roadmap](limitations-and-roadmap.md).
