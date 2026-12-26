# 🧰 Technologies & implementation patterns

> **The stack is intentionally familiar:** a server-rendered Django app, a relational data model, and a small set of focused domain apps.

## Technology inventory

| Layer | Technology | Role in this project |
| --- | --- | --- |
| Language | Python | Application logic and Django configuration |
| Web framework | Django | URL routing, views, ORM, forms, auth, sessions, messages, admin, migrations |
| Database | SQLite | Local development database at `db.sqlite3` |
| Presentation | Django templates, HTML, CSS | Server-rendered pages for patient, pharmacy, and shared workflows |
| Styling / icons / fonts | Tailwind CSS CDN, Lucide CDN, Google Fonts CDN; templates import Plus Jakarta Sans | Visual styling, icons, typography; external network access may be required |
| Test framework | Django test framework | Available, but the app test modules currently contain only placeholders |
| Deployment interface | WSGI / ASGI modules | Standard Django application entry points |

Pinned packages for the current environment are listed in the root `requirements.txt`. This is a requirements manifest, not a full lockfile; validate supported Python/Django versions and update the pins when dependencies change.

## 🏛️ Project patterns in use

- **Django project + domain apps:** `medicine_system` owns settings and root routing; `patients` and `pharmacy` own domain models, forms, views, and route tables.
- **Model–template request cycle:** URL patterns dispatch requests to view functions; views query or update ORM models and render Django templates.
- **ORM relationships:** foreign keys and one-to-one relations express ownership and links between user, patient, pharmacy, medicine, schedule, and history records.
- **Convention-based model validation:** choices and database constraints define some valid states; for example, a unique schedule/date constraint limits duplicate intake logs.
- **Form-driven profile workflows:** Django forms validate patient and pharmacy profile input before saving.
- **Session authentication:** Django’s built-in user model, login/logout helpers, and decorators protect selected workflows.
- **Transactional write flow:** pharmacy dispense handling groups multi-record creation in `transaction.atomic()` so a failed write can roll back the transaction.
- **Post/Redirect/Get:** successful form actions commonly redirect after writes to reduce accidental resubmission.
- **Progressive feature boundary:** templates and domain logic are contained in apps, while shared landing/error pages live in the top-level templates directory.

These are descriptions of patterns present in the code, not a guarantee that every route enforces the same security policy. See [Limitations & roadmap](limitations-and-roadmap.md).

## 🧩 Design trade-offs

- **Server-rendered pages** keep the stack simple and reduce client-side state, but interactive behavior is limited to the JavaScript implemented in templates.
- **SQLite** is convenient for local trials and demos; it is not automatically an appropriate choice for a public, multi-user health-record service.
- **Free-text prescription inputs** make entry flexible but make schedule parsing error-prone. The app does not clinically verify entries.
- **CDN assets** avoid a local front-end build step, but depend on network access and third-party availability.
- **One Django user model for both roles** avoids duplicate authentication systems, but role-specific authorization must be deliberately enforced.

## 🎨 Documentation and visual tone

The docs use emoji as signposts, bold short headings, tables, whitespace, and warning callouts to make scanning easier. The product templates use **Plus Jakarta Sans** where the Google Font is loaded; the Markdown viewer controls documentation fonts, so a readable sans-serif theme is recommended. Use clear heading hierarchy and generous paragraph spacing. The writing uses suspense as a narrative device (“what happens next?”), not fear or medical pressure. If adding screenshots, use fictional data and hide all real names, phone numbers, prescriptions, and account details. Keep contrast and keyboard readability high; favor legibility over decorative effects.
