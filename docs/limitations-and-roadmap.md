# ⚠️ Limitations & improvement roadmap

> **Every prototype has an edge.** Knowing where the edge is matters—especially when records describe health.

This page documents observed implementation behavior, not desired behavior. The app should be treated as local-development software until the high-risk items are fixed and reviewed.

## Known limitations

| Area | Current behavior / risk | Recommended next step |
| --- | --- | --- |
| Public deployment | `DEBUG = True`, wildcard `ALLOWED_HOSTS`, a development-style secret in settings, and SQLite are configured. | Use environment-managed secrets, production settings, an appropriate database, HTTPS, backups, and Django’s deployment checklist. |
| Authentication redirects | Patient and pharmacy login redirect names/defaults are inconsistent; anonymous protected-page redirects may fail. | Define one intentional login route and test every anonymous and cross-role path. |
| Role separation | Some patient routes rely only on `login_required`; the account role is inferred from related profiles, not a central role policy. | Add explicit authorization checks and test role boundaries on every view and data endpoint. |
| Patient lookup | The authenticated lookup endpoint returns whether a phone exists and the associated name, without checking for a pharmacy role. | Restrict endpoint to authorized pharmacy accounts and minimize returned personal data. |
| Patient registration linking | The view contains code to attach a login to a pre-created phone profile, but the registration form rejects a phone already on a profile. | Define a safe, verified account-claim flow; do not silently link accounts by phone alone. |
| Dose schedule interpretation | Frequency is free text; one-digit `x-y-z` parsing and keyword/time parsing can be ambiguous. Unrecognized values fall back to 09:00. | Replace free text parsing with explicit, validated schedule fields and clinician/pharmacist-confirmed values. |
| Duration boundary | The dispense flow sets end date to today plus N days, while the dashboard includes both start and end dates. An intended N-day course may therefore match N+1 dates. | Define inclusive/exclusive semantics and add boundary tests. |
| Ongoing records | Dashboard filtering requires `end_date >= today`; blank end dates do not appear there. | Include null end dates when intended, with tests and explicit ongoing status. |
| Reminder wording | Pending entries may be labelled as reminders in the interface, but no push, SMS, email, or scheduled notification is sent. | Use “pending dose” language unless a consent-based notification system is implemented and tested. |
| Data normalization | Medicine and category names are global unique records; doctor reuse is by name and may cross pharmacies. | Scope data appropriately, define duplicate handling, and consider normalized identity rules. |
| Input validation | Pharmacy dispense phone input only checks for non-empty text; free-text dosage/frequency/duration can be inconsistent. | Add server-side validation, clear constraints, and safe handling of malformed input. |
| Account security | Registration calls `create_user()` but does not explicitly invoke configured password validators. | Apply Django password validation consistently and consider stronger authentication controls. |
| Tests | App test modules are placeholders; behavior and access restrictions lack meaningful automated coverage. | Add model, view, role, parsing, boundary, and data-isolation tests before relying on results. |
| Privacy / audit | This is not a hardened health-information platform; no complete audit trail, retention controls, or deployment privacy process is documented. | Define access, audit, retention, breach response, and jurisdiction-specific requirements with qualified reviewers. |
| Dependencies | A pinned `requirements.txt` is present, but it is not a full lockfile and supported runtime versions still need verification. | Keep the manifest tested and document supported Python/Django versions; add a lock strategy if needed. |

## 🧭 Recommended order of work

1. **Safety boundary:** decide whether real/personal data is ever permitted; default to fictional local data.
2. **Access control:** fix login redirects, role checks, patient ownership checks, and lookup permissions.
3. **Input and schedule correctness:** validate prescription fields, replace ambiguous parsing, and resolve date boundaries.
4. **Automated evidence:** test permissions, data isolation, dose updates, parsing, and date-edge behavior.
5. **Operational readiness:** externalize secrets, configure secure production settings, choose managed storage, backups, logging, and dependency versions.
6. **Only then consider enhancements:** notifications, integrations, or expanded roles—with consent, threat modeling, and validation.

## 🧪 Minimum test ideas

- Anonymous, patient, pharmacy, and unrelated authenticated users against each protected route.
- A patient cannot read or update another patient’s records by changing an ID.
- Invalid dose status values are rejected; repeated status updates preserve one log per schedule/date.
- Frequency parser behavior for supported and malformed values; duration parsing and inclusive end-date boundaries.
- Phone normalization, duplicate handling, and safe account/profile linking.
- Dashboard behavior for active, future, expired, and ongoing medicine records.
