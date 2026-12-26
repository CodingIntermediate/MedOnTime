# 🧭 User guide: three journeys through MedOnT

> **Start at the front door. Follow the path for your role.** The screens organize records; they do not issue medical instructions.

## 🧑‍⚕️ Patient: register, review, record

### Create an account

1. Open the home page at `http://127.0.0.1:8000/`.
2. Choose patient registration and submit the requested name, username, phone number, and matching password fields.
3. Sign in through the patient login page.
4. If a pharmacy has already created a profile for the same phone number, the current registration form may reject registration; see [Limitations & roadmap](limitations-and-roadmap.md) rather than attempting to bypass the check.

### Review today’s schedule

1. Open the patient dashboard.
2. Review each medicine, dosage text, scheduled time, and current status.
3. Compare the screen with the current prescription. If information is wrong or unclear, confirm it with a qualified professional or the dispensing pharmacy; the app cannot resolve clinical uncertainty.

### Record a dose status

1. Use the available action for the scheduled dose to select **Taken** or **Skipped**.
2. Submit the action. A successful update records the status for the current local date configured by Django.
3. Open medicine history to review recorded actions. A status is user-entered and is not independently verified.

> 🖼️ **Additional screenshot location:** place the patient medicine-history screenshot here, after the dose-status steps. Save it as `screenshots/medicine-history.png` and use fictional data.

### Other patient pages

- **Medicine details:** review dosage text, instructions, prescriber/pharmacy details where available, and schedule times.
- **Categories:** browse records grouped by their stored body category.
- **Profile:** review or update basic patient details.
- **Logout:** use the portal’s logout control when finished, especially on a shared computer.

> 🖼️ **Screenshot to add:** patient dashboard — `screenshots/patient-dashboard.png`. Use fictional patient and medicine data. See the [screenshot capture guide](screenshots/README.md) before publishing.

## 🏪 Pharmacy staff: prepare the store, record a dispense

### Create the pharmacy account

1. Open `/pharmacy/register/`.
2. Enter the store name, phone, and password.
3. Complete the required store profile when prompted. The dispensing desk remains gated until profile completion.

### Record patient and medicine information

1. Open `/pharmacy/dispense/`.
2. Enter the patient phone number and name. Confirm the correct patient before saving.
3. Add one or more medicine rows. Provide the medicine name, dosage/quantity text, frequency, duration, and category; add a doctor when appropriate.
4. Verify every field against the actual prescription before submission. Frequency and duration are free text and are translated by simple rules; see [Algorithms & business rules](algorithms.md).
5. Submit the dispense form. The app creates or reuses records and adds one pharmacy history entry. A success message confirms saving, not clinical correctness.

### Review and maintain

- Use `/pharmacy/history/` to review the pharmacy’s dispense entries.
- Use `/pharmacy/profile/` to update store information.
- Use the recent history on the dispense page as a quick view; it displays up to ten recent entries, not necessarily only today’s activity.
- Log out when using a shared workstation.

> 🖼️ **Screenshot to add:** pharmacy dispense desk — `screenshots/pharmacy-dispense.png`. Use fictional pharmacy and prescription data. See the [screenshot capture guide](screenshots/README.md) before publishing.

> 🖼️ **Additional screenshot location:** place the pharmacy history screenshot here, after the pharmacy workflow. Save it as `screenshots/pharmacy-history.png` and use fictional data.

## 🛡️ Local administrator / developer

1. Start from the project root; follow [Operations & safety](operations.md) to prepare the environment and migrate the database.
2. Optionally create a Django superuser and open `/admin/`.
3. Use admin access only for local project maintenance. Patient models are registered; pharmacy models are not currently registered.
4. Use fictional records in development. Never publish a database, screenshot, terminal log, or export containing real personal or health information.

## 🗺️ Page map

| Role | Page | Path |
| --- | --- | --- |
| Everyone | Landing page | `/` |
| Patient | Register / login | `/register/` · `/login/` |
| Patient | Dashboard / history / profile | `/dashboard/` · `/medicine-history/` · `/profile/` |
| Patient | Categories | `/categories/` and category detail routes |
| Pharmacy | Register / login | `/pharmacy/register/` · `/pharmacy/login/` |
| Pharmacy | Dispense / history / profile | `/pharmacy/dispense/` · `/pharmacy/history/` · `/pharmacy/profile/` |
| Administrator | Django admin | `/admin/` |

Actual access depends on authentication and profile completion. Known redirect and authorization gaps are listed in [Limitations & roadmap](limitations-and-roadmap.md).
