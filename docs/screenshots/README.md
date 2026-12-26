# 📸 Screenshot gallery and capture guide

> **Show the real workflow—not real people’s private information.** No screenshot assets are currently included. Capture the screens locally, replace all sample values with fictional data, then save approved images in this folder.

## Gallery checklist

| Suggested filename | Screen to capture | Suggested location in the docs |
| --- | --- | --- |
| `landing-page.png` | MedOnT home page | Root `README.md` screenshot gallery |
| `patient-dashboard.png` | Patient dashboard with fictional medicine and dose status | Root `README.md` and patient section in `docs/user-guide.md` |
| `medicine-history.png` | Patient medicine history with fictional dates/statuses | Patient section in `docs/user-guide.md` |
| `pharmacy-dispense.png` | Pharmacy dispense form with fictional details | Root `README.md` and pharmacy section in `docs/user-guide.md` |
| `pharmacy-history.png` | Pharmacy history list with fictional records | Pharmacy section in `docs/user-guide.md` |

## Capture workflow

1. Run the app locally using the steps in [Operations & safety](../operations.md).
2. Use a dedicated demo account and fictional patient, pharmacy, doctor, and medicine values. Never capture the repository database if it contains real information.
3. Navigate to the page and arrange the browser at a consistent desktop viewport. Keep the UI readable; crop browser chrome only if it does not remove useful context.
4. Check every visible detail before saving: names, phone numbers, addresses, passwords, prescriptions, notifications, browser tabs, and account identifiers must be fictional or removed.
5. Save the image in this directory using the filename from the checklist. Prefer PNG for interface captures; resize large images to a reasonable width (about 1400 px) while keeping text legible.
6. Embed it in the appropriate Markdown page using a relative image path and useful alt text, for example:

   `![Patient dashboard showing fictional scheduled doses](docs/screenshots/patient-dashboard.png)`

   From a document inside `docs/`, use `screenshots/patient-dashboard.png` as the relative path.
7. Preview the rendered Markdown and verify the image loads, alt text is descriptive, and sensitive information is absent.

## Accessibility and presentation

- Describe what the screenshot communicates; do not use “image” or “screenshot” as the only alt text.
- Keep essential instructions in text as well as in the image. Do not make color alone convey taken/skipped/pending status.
- Use consistent crop, scale, and spacing for related screens. Keep screenshots close to their workflow steps rather than collecting them all at the end of a long page.
- Do not add decorative overlays that resemble real system alerts or medical instructions.

> **Publishing gate:** a screenshot is ready only after someone has checked the rendered image for private data and confirmed that all displayed records are fictional.
