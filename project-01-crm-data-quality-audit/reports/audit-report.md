# CRM Data Quality Audit — Report

**Date:** _TODO_ · **Data:** synthetic CRM export (seed 42), fixed “today”
2026-12-23 · **Tools:** Python (generation), SQLite (audit queries)

## Executive summary

_TODO: 4–5 lines. Overall data-quality score, worst finding, first fix._

**Data-quality score:** _TODO — define it, e.g. “% of open opportunities
passing all critical checks (owner, amount, close date, stage/probability)”._

## Findings

| # | Check | Records affected | % of relevant records | Severity | Recommended fix | Suggested owner |
|---|---|---|---|---|---|---|
| 1 | Duplicate accounts (same domain) | _TODO_ | | | | |
| 2 | Contacts missing/invalid email | | | | | |
| 3 | Orphan contacts | | | | | |
| 4 | Open opportunities without owner | | | | | |
| 5 | Overdue open opportunities | | | | | |
| 6 | Open opportunities with bad amount | | | | | |
| 7 | Stage/probability mismatch | | | | | |
| 8 | Accounts missing industry/country | | | | | |
| 9 | Stale opportunities (90+ days) | | | | | |
| 10 | Inconsistent country values | | | | | |

## Top-5 fixes, in order

_TODO: priority order with one-line justification each (impact × effort)._

## What I would do in week 1 in a real CRM

_TODO: guardrails first or cleanup first? Who approves merges? How would
you stop new defects while cleaning old ones?_

## Limitations

Synthetic data with deliberately injected defects — rates are illustrative,
not benchmarks. _TODO: anything else this audit cannot prove._
