# ⚙️ Algorithms & business rules

> **The dashboard looks simple. Underneath, a few rules decide what appears—and what gets recorded.** This guide describes current code behavior, not clinical recommendations.

## 1. Pharmacy dispense write flow

When a completed pharmacy profile submits the dispense form, the view:

1. Reads the patient phone/name, optional doctor name, and parallel medicine form lists.
2. Rejects the request if the patient phone is empty.
3. Opens a database transaction.
4. Gets or creates a `PatientProfile` by phone; updates the stored name if a name was entered.
5. Gets or creates a `Doctor` by name if a doctor name was entered.
6. For each non-empty medicine name, gets or creates a global `Medicine` and category record.
7. Converts the free-text duration to a number of days and sets the record start date to today and end date to today plus that number.
8. Parses frequency text into one or more `MedicineSchedule` times.
9. Creates a `DispenseHistory` row and redirects after success.

**Important:** medicine, category, and doctor lookup scopes are global or name-based in current implementation. Do not interpret successful saving as clinical validation.

## 2. Frequency-to-time parsing

The pharmacy view uses `parse_time_patterns()`:

| Input pattern | Current mapping |
| --- | --- |
| Three single digits separated by hyphens, e.g. `1-0-1` | First digit positive → 08:00; second positive → 13:00; third positive → 20:00 |
| Text containing `morning` or `mrng` | Adds 08:00 |
| Text containing `afternoon` or `noon` | Adds 13:00 |
| Text containing `evening` or `night` | Adds 20:00 |
| Recognized clock formats: `%H:%M`, `%I:%M %p`, `%I:%M%p`, `%H:%M:%S` | Adds the parsed time |
| No recognized pattern | Falls back to 09:00 |

Keyword checks can add multiple times when multiple keywords are present. The `x-y-z` regular expression accepts only one digit in each position, and does not interpret arbitrary dose counts. The fallback may hide a malformed entry rather than reject it. Confirm schedule times against the source prescription.

## 3. Duration-to-days conversion

`parse_period_to_days()` extracts the first sequence of digits. If none exists, it uses 7. It then applies these multipliers:

- text containing `month`: number × 30
- text containing `week`: number × 7
- text containing `year`: number × 365
- otherwise: number is treated as days

The function is a convenience parser, not a calendar-aware duration engine. For example, months and years are approximations. The form’s actual wording and parsed number should be checked before saving.

## 4. Dashboard selection and status

For the current local date (`timezone.localdate()`), the patient dashboard selects records where:

- `start_date` is on or before today; and
- `end_date` is on or after today.

It loads schedules for those records in intake-time order. For each schedule, it looks up an intake log for that schedule and today. If no log exists, the displayed status is inferred as `pending`; no pending log is necessarily stored at this point.

Dose labels are derived from the schedule hour:

- before 12:00 → morning
- 12:00 through 16:59 → afternoon
- 17:00 onward → night

The pending list is a dashboard display only. No notification job or delivery channel is implemented. Blank end dates are excluded by the current date filter.

## 5. Taken / skipped updates

The patient dose action accepts POST only and checks that the schedule belongs to the logged-in patient. The submitted status must be among the model’s allowed choices. It then gets or creates a log for the schedule and today:

- `taken` sets `taken_at` to the current time.
- `skipped` clears `taken_at`.
- If a log already exists for that day, its status is updated.

A database unique constraint on `(schedule, scheduled_date)` is the final guard against duplicate daily rows. This is a record of the user’s action—not proof that a medicine was physically taken.

## 6. Date semantics to verify

The dispense view sets `end_date = today + N days`, and the dashboard query includes both start and end dates (`start_date <= today <= end_date`). Counting both endpoints means a record may be active across N+1 calendar dates. Product requirements and tests should decide whether entered duration means inclusive treatment days or an endpoint offset.
