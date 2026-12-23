# Data Dictionary — Synthetic CRM Export

All values invented by `../src/generate_synthetic_crm.py` (seed 42).
Domains use `.example.com`. Fixed “today” for ageing: **2026-12-23**.

## accounts.csv
| Field | Type | Notes |
|---|---|---|
| account_id | text | `ACC-####`; injected duplicates use `ACC-D###` |
| account_name | text | Duplicates may differ by case/punctuation |
| domain | text | Best duplicate-detection key |
| industry | text | Sometimes blank (defect) |
| country | text | Sometimes blank or inconsistently spelled (defect) |
| employee_count | integer | Banded values |
| created_date | date | ISO `YYYY-MM-DD` |
| owner | text | `owner_a`–`owner_e`; sometimes blank (defect) |

## contacts.csv
| Field | Type | Notes |
|---|---|---|
| contact_id | text | `CON-####` |
| first_name / last_name | text | Invented names |
| email | text | Sometimes blank or invalid (defect) |
| account_id | text | Sometimes blank = orphan contact (defect) |
| title | text | Sometimes blank (normal, not necessarily a defect) |
| created_date | date | ISO |

## opportunities.csv
| Field | Type | Notes |
|---|---|---|
| opportunity_id | text | `OPP-####` |
| account_id | text | Links to accounts |
| opportunity_name | text | Account + deal type |
| stage | text | Prospecting / Qualification / Proposal / Negotiation / Closed Won / Closed Lost |
| probability | integer | Expected: 10/25/50/75/100/0 by stage; mismatches injected |
| amount_eur | integer | Sometimes blank, 0 or negative on open deals (defect) |
| close_date | date | Open deals sometimes already past (defect) |
| owner | text | Sometimes blank on open deals (defect) |
| created_date | date | ISO |
| last_activity_date | date | 90+ days before 2026-12-23 = stale |
