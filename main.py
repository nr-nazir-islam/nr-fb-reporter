#!/usr/bin/env python3
"""
NR FB Reporter
Prepares truthful Facebook reports and opens Facebook's official Help Center.
It does not submit reports, mass-report accounts, or access Facebook accounts.
"""

from datetime import datetime, timezone
from pathlib import Path
from urllib.parse import urlparse
import json
import webbrowser

DATA_FILE = Path("report_cases.json")
FACEBOOK_HELP = "https://www.facebook.com/help/181495968648557"

CATEGORIES = {
    "1": ("Fake account", "The profile appears to use a fabricated identity."),
    "2": ("Impersonation", "The profile appears to impersonate a real person or organization."),
    "3": ("Scam / fraud", "The profile appears to be involved in deceptive or fraudulent activity."),
    "4": ("Harassment / bullying", "The profile appears to be used to harass or bully someone."),
    "5": ("Spam", "The profile appears to post repetitive or unwanted content."),
    "6": ("Other policy violation", "Describe the specific content and the relevant policy concern."),
}


def valid_facebook_url(value: str) -> bool:
    try:
        parsed = urlparse(value.strip())
        host = (parsed.hostname or "").lower()
        return parsed.scheme in {"http", "https"} and (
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
        print("Warning: could not read report_cases.json; starting with an empty list.")
        return []


def save_case(case):
    cases = load_cases()
    cases.append(case)
    DATA_FILE.write_text(
        json.dumps(cases, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )


def open_official_help():
    print("\nOpening Facebook's official Help Center in your default browser...")
    print("Facebook may require you to log in or may restrict some report forms.")
    webbrowser.open(FACEBOOK_HELP)


def prepare_report():
    print("\nReport categories:")
    for key, (name, _) in CATEGORIES.items():
        print(f"  {key}. {name}")

    choice = input("\nChoose category: ").strip()
    if choice not in CATEGORIES:
        print("Invalid category.")
        return

    name, guidance = CATEGORIES[choice]
    profile_url = input("Facebook profile or content URL: ").strip()
    if not valid_facebook_url(profile_url):
        print("Please enter a valid https://www.facebook.com/... or https://fb.com/... URL.")
        return

    details = input("Factual details (optional): ").strip()
    evidence = input("Evidence filename or reference (optional): ").strip()

    case = {
        "created_at": datetime.now(timezone.utc).isoformat(),
        "category": name,
        "profile_url": profile_url,
        "details": details,
        "evidence_reference": evidence,
        "status": "Prepared - not submitted",
    }
    save_case(case)

    print("\n--- Report preparation summary ---")
    print(f"Category: {name}")
    print(f"Profile/content: {profile_url}")
    print(f"Guidance: {guidance}")
    print(f"Saved locally to: {DATA_FILE.resolve()}")
    print("\nOpen the profile/content on Facebook, use its Report option,")
    print("choose the most accurate reason, and submit only a truthful report.")
    print("This program cannot submit the report on your behalf.")
    if input("\nOpen Facebook Help Center now? (y/N): ").strip().lower() == "y":
        open_official_help()


def show_history():
    cases = load_cases()
    if not cases:
        print("\nNo locally saved cases.")
        return
    print(f"\nSaved cases: {len(cases)}")
    for index, case in enumerate(cases, 1):
        print(f"\n{index}. {case.get('category', 'Unknown')} | {case.get('created_at', '')}")
        print(f"   URL: {case.get('profile_url', '')}")
        print(f"   Status: {case.get('status', '')}")


def main():
    print("=" * 42)
    print("          NR FB REPORTER")
    print("     Responsible reporting assistant")
    print("=" * 42)
    print("1. Prepare a report")
    print("2. View local report history")
    print("3. Open official Facebook Help Center")
    print("0. Exit")
    while True:
        choice = input("\nSelect: ").strip()
        if choice == "1":
            prepare_report()
        elif choice == "2":
            show_history()
        elif choice == "3":
            open_official_help()
        elif choice == "0":
            print("Goodbye.")
            break
        else:
            print("Choose 1, 2, 3, or 0.")


if __name__ == "__main__":
    main()
