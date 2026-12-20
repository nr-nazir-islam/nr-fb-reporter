# NR FB Reporter

A Python command-line assistant for organizing accurate Facebook policy reports.

## Features

- Seven report categories: fake account, impersonation, scam/fraud, harassment/bullying, spam, threatening content, and other policy concerns.
- Strict HTTPS URL validation for Facebook and fb.com domains.
- Factual description, date observed, and evidence-reference fields.
- Saves case history locally in `report_cases.json`.
- Generates a separate readable draft in `report_drafts/` for each case.
- Opens Facebook's official Help Center or impersonation form.
- Uses only Python's standard library; no third-party packages required.

## Run

Requires Python 3.9 or newer:

```powershell
python main.py
```

## Important

This is a **report preparation tool**, not an automated reporting bot. It does not log in to Facebook, collect credentials/cookies, submit reports, mass-report profiles, or bypass Facebook's safeguards. Facebook controls its reporting process and may require an account or additional verification.

Only submit accurate reports about content that genuinely violates platform rules. Do not use this tool to target, harass, or coordinate reports against someone.
