# 💡 Purpose, users & scope

> **The quiet problem:** a prescription can be clear at the counter and hard to keep organized days later. MedOnT gives patients and pharmacy staff a shared place to record medicine details and track dose status.

## 🎯 System purpose

MedOnT is a Django web application that combines two workflows:

- A **patient portal** to review recorded medicines and schedules, mark a scheduled dose as taken or skipped, and inspect intake history.
- A **pharmacy portal** to create a dispensing-history entry and record patient-linked medicines, free-text dosage instructions, categories, and schedules.

Its purpose is **organization and record-keeping**. It does not validate that a prescription is clinically appropriate, prescribe or recommend treatment, contact a clinician, or send reminders.

## 👥 End users

### Patients

People with a patient account can view their own profile-linked medicine records, today’s schedules, dose status, and history. Registration is intended for patients; a pharmacy may also create a patient profile when recording a dispense.

### Pharmacy staff

A pharmacy account is used by staff to maintain a store profile, record a patient and prescription information, and review that pharmacy’s dispensing history. The pharmacy profile must be completed before the dispensing workflow is available.

### Local project administrator / developer

A developer runs the app locally, applies database migrations, and may create a Django superuser for the built-in admin. The admin is a technical management interface, not a substitute for clinical governance or a defined production staff-permissions model.

## 🤔 Why this system?

- **Separate journeys, related information:** patient tracking and pharmacy recording are different tasks, but both contribute to one record flow.
- **Less dependence on memory alone:** the patient dashboard presents scheduled entries and a place to record status. It does not push alerts.
- **A traceable workflow:** dispensing activity has a timestamped pharmacy/patient history entry; dose status is date-specific.
- **A practical prototype:** Django authentication, forms, database models, and templates provide a compact base for learning and further development.

These are product intentions, not evidence that the system improves adherence or health outcomes.

## 🧱 Scope boundaries

**Included now:** account flows, profiles, medicine/category records, schedule records, take/skip logs, dispense history, templates, and local SQLite development.

**Not included:** diagnosis, clinical decision support, drug interaction checking, inventory, billing, e-prescribing integrations, verified identity, multi-factor authentication, real reminders, audit-grade change history, or production-grade health-data controls.

## ✅ Use responsibly

Treat every medicine and dosage value as user-entered information. Verify it against the source prescription. Do not use the app to choose, stop, change, or delay treatment. For medical questions, ask a qualified professional; for urgent symptoms, use local emergency services.
