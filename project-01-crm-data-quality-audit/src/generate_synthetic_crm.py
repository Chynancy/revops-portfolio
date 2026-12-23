#!/usr/bin/env python3
"""
Generate a synthetic CRM export for the data-quality audit project.

All data is invented by this script (seeded, reproducible). No employer,
customer or employee data is used. Deliberate defects are injected at known
rates so the audit queries have something real to find:

- duplicate accounts (same domain, slightly different name)
- contacts with missing or invalid email addresses
- contacts not linked to any account
- opportunities with no owner
- open opportunities whose close date is already in the past
- open opportunities with missing / zero / negative amounts
- stage vs probability mismatches
- accounts missing industry or country
- stale opportunities (no activity in 90+ days)
- inconsistent country spellings (e.g. "Finland" vs "FINLAND" vs "FI")

Usage:
    python3 src/generate_synthetic_crm.py            # writes to ../data/
    python3 src/generate_synthetic_crm.py --seed 7   # different dataset

Standard library only. Python 3.10+.
"""

from __future__ import annotations

import argparse
import csv
import random
from datetime import date, timedelta
from pathlib import Path

FIRST_NAMES = [
    "Aino", "Elias", "Sofia", "Onni", "Venla", "Leo", "Ella", "Niilo",
    "Aada", "Eino", "Mila", "Oliver", "Helmi", "Aleksi", "Lumi", "Joel",
    "Amara", "Chidi", "Fatima", "Lars", "Ingrid", "Mateo", "Priya", "Kenji",
]
LAST_NAMES = [
    "Korhonen", "Virtanen", "Maki", "Nieminen", "Laine", "Jarvinen",
    "Lehtonen", "Saarinen", "Okafor", "Adeyemi", "Haddad", "Lindqvist",
    "Garcia", "Sharma", "Tanaka", "Novak",
]
COMPANY_STEMS = [
    "Northbeam", "Keto", "Harbor", "Lumen", "Fjord", "Atlas", "Vertex",
    "Solace", "Birch", "Cobalt", "Meadow", "Summit", "Orbit", "Pinecrest",
    "Halcyon", "Drift", "Ember", "Glacier", "Harvest", "Ironwood",
]
COMPANY_SUFFIXES = ["Oy", "Labs", "Group", "Systems", "Works", "HQ", "Partners"]
INDUSTRIES = [
    "SaaS", "Fintech", "Healthcare", "Logistics", "Retail",
    "Manufacturing", "Education", "Energy",
]
COUNTRIES_CLEAN = ["Finland", "Sweden", "Germany", "Netherlands", "Estonia"]
COUNTRIES_MESSY = ["FINLAND", "FI", "finland ", "Sverige", "DE", "Holland"]
OWNERS = ["owner_a", "owner_b", "owner_c", "owner_d", "owner_e"]
STAGES = [
    ("Prospecting", 10),
    ("Qualification", 25),
    ("Proposal", 50),
    ("Negotiation", 75),
    ("Closed Won", 100),
    ("Closed Lost", 0),
]
OPEN_STAGES = STAGES[:4]


def slug(name: str) -> str:
    return "".join(ch for ch in name.lower() if ch.isalnum())


def make_accounts(rng: random.Random, n: int = 220) -> list[dict]:
    accounts = []
    used_domains: set[str] = set()
    for i in range(1, n + 1):
        # Unique names/domains in the "clean" base set, so the only
        # duplicates in the data are the deliberately injected ones.
        while True:
            name = f"{rng.choice(COMPANY_STEMS)} {rng.choice(COMPANY_STEMS)} {rng.choice(COMPANY_SUFFIXES)}"
            domain = f"{slug(name)}.example.com"
            if domain not in used_domains:
                used_domains.add(domain)
                break
        industry = rng.choice(INDUSTRIES)
        country = rng.choice(COUNTRIES_CLEAN)
        # Inject defects.
        if rng.random() < 0.08:
            industry = ""  # missing industry
        if rng.random() < 0.06:
            country = ""  # missing country
        elif rng.random() < 0.10:
            country = rng.choice(COUNTRIES_MESSY)  # inconsistent spelling
        accounts.append(
            {
                "account_id": f"ACC-{i:04d}",
                "account_name": name,
                "domain": domain,
                "industry": industry,
                "country": country,
                "employee_count": rng.choice([5, 12, 25, 50, 120, 300, 850]),
                "created_date": (date(2025, 1, 1) + timedelta(days=rng.randint(0, 540))).isoformat(),
                "owner": rng.choice(OWNERS) if rng.random() > 0.04 else "",
            }
        )
    # Inject duplicate accounts: same domain, name variant, new id.
    duplicates = []
    for j, src in enumerate(rng.sample(accounts, 18), start=1):
        dup = dict(src)
        dup["account_id"] = f"ACC-D{j:03d}"
        dup["account_name"] = src["account_name"].upper() if j % 2 else src["account_name"] + "."
        duplicates.append(dup)
    return accounts + duplicates


def make_contacts(rng: random.Random, accounts: list[dict], n: int = 640) -> list[dict]:
    contacts = []
    for i in range(1, n + 1):
        first, last = rng.choice(FIRST_NAMES), rng.choice(LAST_NAMES)
        account = rng.choice(accounts)
        email = f"{first.lower()}.{last.lower()}@{account['domain']}"
        account_id = account["account_id"]
        # Inject defects.
        r = rng.random()
        if r < 0.05:
            email = ""  # missing email
        elif r < 0.09:
            email = f"{first.lower()}.{last.lower()}@not-an-email"  # invalid: no TLD dot in domain part check
            email = f"{first.lower()} {last.lower()}@{account['domain']}"  # invalid: space
        if rng.random() < 0.04:
            account_id = ""  # orphan contact
        contacts.append(
            {
                "contact_id": f"CON-{i:04d}",
                "first_name": first,
                "last_name": last,
                "email": email,
                "account_id": account_id,
                "title": rng.choice(["Ops Manager", "Founder", "RevOps Lead", "Analyst", "Director", ""]),
                "created_date": (date(2025, 1, 1) + timedelta(days=rng.randint(0, 540))).isoformat(),
            }
        )
    return contacts


def make_opportunities(rng: random.Random, accounts: list[dict], n: int = 480) -> list[dict]:
    today = date(2026, 12, 23)  # fixed "today" so results are reproducible
    opps = []
    for i in range(1, n + 1):
        account = rng.choice(accounts)
        stage, probability = rng.choice(STAGES)
        amount = rng.choice([1200, 3500, 6000, 12000, 25000, 48000, 90000])
        if stage in ("Closed Won", "Closed Lost"):
            close_date = today - timedelta(days=rng.randint(1, 180))
        else:
            close_date = today + timedelta(days=rng.randint(5, 180))
        # Most deals touched recently; ~15% are stale (90+ days).
        stale_days = rng.randint(91, 200) if rng.random() < 0.15 else rng.randint(0, 60)
        last_activity = today - timedelta(days=stale_days)
        owner = rng.choice(OWNERS)
        # Inject defects (mostly on open deals, where they hurt the forecast).
        if stage not in ("Closed Won", "Closed Lost"):
            if rng.random() < 0.07:
                owner = ""  # no owner
            if rng.random() < 0.10:
                close_date = today - timedelta(days=rng.randint(1, 90))  # overdue, still open
            r = rng.random()
            if r < 0.05:
                amount = ""  # missing amount
            elif r < 0.08:
                amount = 0  # zero amount
            elif r < 0.10:
                amount = -amount  # negative amount
            if rng.random() < 0.08:
                probability = rng.choice([5, 40, 90, 100])  # stage/probability mismatch
        opps.append(
            {
                "opportunity_id": f"OPP-{i:04d}",
                "account_id": account["account_id"],
                "opportunity_name": f"{account['account_name']} - {rng.choice(['New Business', 'Expansion', 'Renewal', 'Pilot'])}",
                "stage": stage,
                "probability": probability,
                "amount_eur": amount,
                "close_date": close_date.isoformat(),
                "owner": owner,
                "created_date": min(
                    close_date - timedelta(days=rng.randint(20, 160)),
                    today - timedelta(days=rng.randint(1, 60)),
                ).isoformat(),
                "last_activity_date": last_activity.isoformat(),
            }
        )
    return opps


def write_csv(path: Path, rows: list[dict]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8") as fh:
        writer = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows):>4} rows -> {path}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=42, help="Random seed (default 42)")
    parser.add_argument(
        "--out",
        type=Path,
        default=Path(__file__).resolve().parent.parent / "data",
        help="Output directory (default: ../data)",
    )
    args = parser.parse_args()

    rng = random.Random(args.seed)
    accounts = make_accounts(rng)
    contacts = make_contacts(rng, accounts)
    opportunities = make_opportunities(rng, accounts)

    write_csv(args.out / "accounts.csv", accounts)
    write_csv(args.out / "contacts.csv", contacts)
    write_csv(args.out / "opportunities.csv", opportunities)
    print("Synthetic data only - safe to commit and share.")


if __name__ == "__main__":
    main()
