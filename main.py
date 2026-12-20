#!/usr/bin/env python3
"""
NR FB Reporter — responsible report-preparation assistant.

Prepares truthful report drafts and opens Facebook's official reporting pages.
It does NOT log in, use cookies, submit reports, mass-report, or bypass platform controls.
"""

from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
import json
import re
import webbrowser

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "report_cases.json"
DRAFT_DIR = ROOT / "report_drafts"
HELP_URL = "https://www.facebook.com/help/181495968648557"
IMPERSONATION_URL = "https://www.facebook.com/help/contact/295309487309948"

CATEGORIES = {
    "1": ("Fake account", "A profile appears to use a fabricated identity."),
    "2": ("Impersonation", "A profile appears to pretend to be a real person or organization."),
    "3": ("Scam or fraud", "Content appears to involve deception, fraud, or an attempt to obtain money or information."),
    "4": ("Harassment or bullying", "Content appears to target someone with harassment or bullying."),
    "5": ("Spam", "Content appears repetitive, deceptive, or unwanted."),
    "6": ("Threatening content", "Content appears to contain a credible threat or encouragement of violence."),
    "7": ("Other policy concern", "Describe the specific content and the policy concern in factual terms."),
}

def valid_facebook_url(value: str) -> bool:
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower().rstrip(".")
        return parsed.scheme == "https" and (
            host == "facebook.com" or host.endswith(".facebook.com")
            or host == "fb.com" or host.endswith(".fb.com")
        )
    except ValueError:
        return False

def load_cases():
    if not DATA_FILE.exists():
        return []
    try:
        data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
        return data if isinstance(data, list) else []
    except (OSError, json.JSONDecodeError):
        print("Warning: history file could not be read.")
        return []

def save_cases(cases):
    DATA_FILE.write_text(json.dumps(cases, ensure_ascii=False, indent=2), encoding="utf-8")

def make_case_id():
    return datetime.now(timezone.utc).strftime("NR-%Y%m%d-%H%M%S")

def open_url(url):
    print("Opening:", url)
    webbrowser.open(url)

def prepare_report():
    print("\nREPORT CATEGORIES")
    for key, (label, _) in CATEGORIES.items():
        print(f" {key}. {label}")
    choice = input("\nCategory number: ").strip()
    if choice not in CATEGORIES:
        print("Invalid category.")
        return

    category, guidance = CATEGORIES[choice]
    url = input("Facebook content/profile URL (https://...): ").strip()
    if not valid_facebook_url(url):
        print("Invalid URL. Use an HTTPS facebook.com or fb.com address.")
        return

    facts = input("What specifically happened? (factual, optional): ").strip()
    date_seen = input("When did you see it? (optional): ").strip()
    evidence = input("Evidence filename/reference (optional; do not paste passwords/private data): ").strip()

    print("\nBefore saving: only report content you reasonably believe violates the rules.")
    truthful = input("Are these details accurate to the best of your knowledge? (y/N): ").strip().lower()
    if truthful != "y":
        print("Not saved. Please verify the information first.")
        return

    case = {
        "case_id": make_case_id(),
        "created_at": datetime.now(timezone.utc).isoformat(),
        "category": category,
        "url": url,
        "facts": facts,
        "date_seen": date_seen,
        "evidence_reference": evidence,
        "status": "Draft prepared — not submitted",
    }
    cases = load_cases()
    cases.append(case)
    save_cases(cases)

    DRAFT_DIR.mkdir(exist_ok=True)
    safe_id = re.sub(r"[^A-Za-z0-9_-]", "_", case["case_id"])
    draft_path = DRAFT_DIR / f"{safe_id}.txt"
    draft = (
        "NR FB REPORT — DRAFT ONLY\n"
        "=========================\n"
        f"Case ID: {case['case_id']}\n"
        f"Category: {category}\n"
        f"Content URL: {url}\n"
        f"Date observed: {date_seen or 'Not provided'}\n\n"
        "FACTUAL DESCRIPTION\n"
        f"{facts or 'Not provided — add a factual description before submitting.'}\n\n"
        "EVIDENCE REFERENCE\n"
        f"{evidence or 'None provided'}\n\n"
        f"Category guidance: {guidance}\n\n"
        "STATUS: NOT SUBMITTED. Review the details and submit manually through Facebook.\n"
    )
    draft_path.write_text(draft, encoding="utf-8")

    print("\nSaved successfully.")
    print("Case ID:", case["case_id"])
    print("Draft:", draft_path)
    print("History:", DATA_FILE)
    print("No report has been sent to Facebook.")

    if input("\nOpen Facebook reporting Help Center? (y/N): ").strip().lower() == "y":
        if choice == "2":
            open_url(IMPERSONATION_URL)
        else:
            open_url(HELP_URL)

def show_history():
    cases = load_cases()
    if not cases:
        print("\nNo saved report drafts yet.")
        return
    print(f"\nSAVED CASES: {len(cases)}")
    for i, case in enumerate(cases, 1):
        print(f"\n{i}. {case.get('case_id', 'N/A')} | {case.get('category', 'N/A')}")
        print("   URL:", case.get("url", ""))
        print("   Status:", case.get("status", ""))

def open_reporting_page():
    print("\n1. Facebook Help Center")
    print("2. Impersonation / fake account form")
    choice = input("Choose: ").strip()
    if choice == "1":
        open_url(HELP_URL)
    elif choice == "2":
        open_url(IMPERSONATION_URL)
    else:
        print("Invalid choice.")

def main():
    print("=" * 48)
    print("                 NR FB REPORTER")
    print("        Responsible report preparation tool")
    print("=" * 48)
    print("This tool prepares drafts; it never submits reports.")
    while True:
        print("\n[1] Prepare a report draft")
        print("[2] View saved case history")
        print("[3] Open official Facebook reporting pages")
        print("[0] Exit")
        choice = input("\nSelect: ").strip()
        if choice == "1":
            prepare_report()
        elif choice == "2":
            show_history()
        elif choice == "3":
            open_reporting_page()
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Choose 1, 2, 3, or 0.")

if __name__ == "__main__":
    main()
