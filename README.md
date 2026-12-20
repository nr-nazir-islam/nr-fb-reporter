# NR FB Reporter

A Python command-line assistant for organizing accurate Facebook policy-report cases.

## Features

- Seven report categories: fake account, impersonation, scam/fraud, harassment/bullying, spam, threatening content, and other policy concerns.
- Strict HTTPS URL validation for Facebook and fb.com domains.
- Separate factual description, date observed, and evidence-reference fields for each case.
- Saves case history locally in `report_cases.json`.
- Generates a separate readable draft in `report_drafts/` for each case.
- Opens Facebook's official Help Center or impersonation form.
- Imports Facebook URLs from a local TXT/CSV file, removes duplicates, and lets you choose the number of cases to prepare in the current batch (1–20).
- During batch preparation, asks for a distinct factual description for every URL; optional date and evidence-reference text can also be entered separately.
- Includes a manual HTTP/HTTPS proxy profile settings menu (option 8), saved locally in `proxy_config.json`; this is configuration only and does not route Facebook reporting traffic.\n- Organizes saved cases into four local review lists: Fake account, Impersonation, Scam/Fraud, and Harassment/Bullying (menu option 7).\n- Exports saved case history to `report_cases_export.csv`.
- Uses only Python's standard library; no third-party packages required.

## Run

Requires Python 3.9 or newer:

```powershell
python main.py
```

## Bulk case workflow

1. Put Facebook URLs in a local `.txt` or `.csv` file.
2. Run the program and choose **[4] Import TXT/CSV**.
3. Enter how many cases to prepare in this batch (1–20).
4. Select the relevant category and confirm that the entries are genuine, individually reviewable concerns.
5. Enter a separate factual description for each URL. Do not reuse a generic message; describe only what you personally verified for that specific case.
6. Review each separate file in `report_drafts/` and decide individually whether a report is appropriate.
7. Choose **[5] Export case history** to create `report_cases_export.csv`.

The importer skips URLs already present in the local case history.

## Important

This is a **local report case manager**, not an automated reporting bot. The proxy setting is only a locally stored endpoint profile; the app does not make Facebook network requests, test proxy connectivity, rotate IPs, or use proxies to evade rate limits. It does not include proxy rotation, VPN rotation, IP masking, or routing intended to evade platform rate limits or enforcement. It does not scrape Facebook, log in, collect credentials/cookies, submit reports, automate browser actions, coordinate reporting, or bypass Facebook's safeguards. Batch size controls only how many separate local case drafts are prepared in one run; it does not send reports as a batch. Every draft requires its own factual description and individual review. Facebook controls its reporting process and may require an account or additional verification.

Only submit accurate reports about content that genuinely violates platform rules. Do not use this tool to target, harass, or coordinate reports against someone.
