# NR FB Reporter

A Python command-line assistant for organizing accurate Facebook policy reports.

## Features

- Seven report categories: fake account, impersonation, scam/fraud, harassment/bullying, spam, threatening content, and other policy concerns.
- Strict HTTPS URL validation for Facebook and fb.com domains.
- Factual description, date observed, and evidence-reference fields.
- Saves case history locally in `report_cases.json`.
- Generates a separate readable draft in `report_drafts/` for each case.
- Opens Facebook's official Help Center or impersonation form.
- Imports up to 20 Facebook URLs from a local TXT/CSV file, removes duplicates, and creates separate drafts that require individual review.
- Exports saved case history to `report_cases_export.csv`.
- Uses only Python's standard library; no third-party packages required.

## Run

Requires Python 3.9 or newer:

```powershell
python main.py
```

## Bulk case workflow

1. Put one or more Facebook URLs in a local `.txt` or `.csv` file.
2. Run the program and choose **[4] Import TXT/CSV**.
3. Select the relevant category and confirm that the entries are genuine, individually reviewable concerns.
4. Review each separate file in `report_drafts/`, add its own facts/date/evidence, and decide individually whether a report is appropriate.
5. Choose **[5] Export case history** to create `report_cases_export.csv`.

The importer accepts a maximum of 20 unique URLs per batch and skips URLs already in the local case history.

## Important

This is a **local report case manager**, not an automated reporting bot. Its bulk import only organizes URLs supplied by you: it does not scrape Facebook, log in, collect credentials/cookies, submit reports, automate browser actions, coordinate reporting, or bypass Facebook's safeguards. Bulk import is limited to 20 unique URLs at a time; every draft must be individually reviewed and completed with its own factual description and evidence before you decide whether to use Facebook's official process. Facebook controls its reporting process and may require an account or additional verification.

Only submit accurate reports about content that genuinely violates platform rules. Do not use this tool to target, harass, or coordinate reports against someone.
