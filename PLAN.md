# RevOps Portfolio — Project-Based Learning Plan

**For:** Chimdimma (Chidimma Nancy Ibe)  
**Goal:** Build hirable Revenue Operations skills by *doing* — and finish with a GitHub portfolio you can link on applications and talk through honestly in interviews.  
**Starting point (honest):** Strengths in people operations, customer operations QA, systems/process work, data quality and reporting (Excel/Sheets, Zoho People/Analytics). Currently learning Salesforce Administrator, SQL and Python — no milestones claimed until these projects prove them.  
**Time:** 6–8 weeks part-time. At ~5 hours/week this is an 8-week plan; at ~7 hours/week it fits in 6 weeks. Designed to sit alongside the job search, writing coach and €100/day goal — not replace them.  
**Golden rule:** Synthetic data only. No employer, customer or employee data from Nomba, Union Bank, Katrium, AfterQuery or anywhere else — ever. Every dataset here is generated, seeded and labelled synthetic. That protects you legally *and* is itself a talking point: “I designed the data so the portfolio is safe to share.”

---

## Why projects, not just courses

Episode 1 of *RevOps Briefing* made the point: hiring managers for RevOps intern/trainee roles cannot see “currently learning SQL” — but they *can* click a repo, read a two-page audit report, and see clean SQL, a funnel definition table, and a dashboard. Each project below therefore produces three things:

1. **A skill** you actually practise (not just watch).
2. **An artefact** a stranger can judge in 3 minutes (report, dashboard, screenshots, README).
3. **An interview story** with a beginning (problem), middle (method) and end (finding/recommendation) — told honestly as a learning project.

## The sequence at a glance

| # | Project | Weeks | New skill focus | Strength it builds on | Headline artefact |
|---|---|---|---|---|---|
| 1 | CRM Data Quality Audit (SQL + Python) | 1–2 | SQL querying, Python CSV handling | Data quality, Zoho records, QA eye | Audit report with scored findings + fix list |
| 2 | Funnel Metrics Dashboard | 3–4 | Metric definitions, SQL aggregation, visualisation | Reporting, headcount/attrition metrics | One-page dashboard + definitions doc |
| 3 | QA Scorecard Analytics | 5–6 | Analysis writing, calibration stats, Python charts | Union Bank QA scorecards, coaching | Analytics report: where scoring drifts and why |
| 4 | Salesforce Automation Case Study | 7–8 | Trailhead, Flow, validation rules, lead routing | Onboarding/offboarding automation | Case study with screenshots + process map |

Order matters: Project 1 teaches you to *trust* data, Project 2 to *measure* with it, Project 3 to *analyse* people/process data (your home turf, now with code), Project 4 to *fix the process in the system* so the problems in Projects 1–2 stop happening. That arc — audit → measure → analyse → automate — is literally a RevOps job description.

**Weekly rhythm (5 hrs):** two 90-minute build sessions + one 2-hour write-up/polish session. Write-up is not optional: an undocumented project does not exist to a hiring manager. This also feeds the writing-coach programme — each project report is a reporting/analysis exercise.

---

## Project 1 — CRM Data Quality Audit in SQL + Python (Weeks 1–2)

**The story:** “I generated a synthetic CRM export (accounts, contacts, opportunities), loaded it into SQLite, and audited it the way a RevOps analyst would before a migration or a forecast call.”

**Skills proven**
- SQL: `SELECT`, `WHERE`, `GROUP BY`, `JOIN`, `CASE`, NULL handling, duplicate detection with `HAVING COUNT(*) > 1`
- Python (standard library only): reading/writing CSV, seeded data generation, basic validation checks
- RevOps judgement: what counts as a data-quality defect, severity scoring, fix prioritisation

**Deliverables**
- `src/generate_synthetic_crm.py` — seeded generator (already scaffolded; you run and extend it)
- `data/` — generated `accounts.csv`, `contacts.csv`, `opportunities.csv` + `DATA_DICTIONARY.md`
- `sql/` — numbered audit queries, one file per check, each with a comment header: *question, why it matters, result*
- `reports/audit-report.md` — findings table (check, rows affected, % of records, severity, recommended fix, owner), top-5 fixes, “what I would do in week 1 in a real CRM”
- A simple data-quality score (e.g. % of records passing all critical checks), defined explicitly so it can be re-run after fixes

**Checks to include (pick at least 10):** duplicate accounts by normalised name/domain; contacts with missing/invalid email; contacts not linked to an account; opportunities with no owner; close date in the past but stage still open; amount missing/zero/negative on open deals; stage–probability mismatch; accounts with no industry/country; stale opportunities (no activity field updated in 90+ days); inconsistent country/industry spellings.

**Done when:** a stranger can clone the repo, run the generator, run the queries, and reproduce your headline numbers exactly.

**Interview line (honest):** “This is a synthetic-data learning project, not client work. I designed the defects, then audited them — which taught me how RevOps teams scope a cleanup before trusting a forecast. In my people-ops role I kept records for 150+ employees accurate in Zoho; this is me applying that same discipline to CRM data with SQL.”

## Project 2 — Funnel Metrics Dashboard (Weeks 3–4)

**The story:** “Using the cleaned synthetic pipeline from Project 1, I defined the funnel properly — stages, entry/exit criteria, conversion, velocity — then built a dashboard a sales leader could actually use.”

**Skills proven**
- Metric definition (the most underrated RevOps skill): numerator, denominator, time window, exclusions — written down *before* charting
- SQL aggregation: conversion by stage, cohort by created month, stage ageing, win rate by segment/owner
- Visualisation: Python charts (matplotlib if available) or a clean Excel/Sheets dashboard — either is fine; label every axis, show n=, no chartjunk
- Caveat-writing: small samples, synthetic data, what would change with real data

**Deliverables**
- `METRIC_DEFINITIONS.md` — funnel stages with entry/exit criteria; each metric defined in one table row (name, formula, grain, window, caveats)
- `sql/` — queries behind every number on the dashboard (no hand-typed figures)
- Dashboard image(s) in `reports/` + a one-page `reports/funnel-readout.md`: what the funnel says, where it leaks, two hypotheses, what you would test next
- A “funnel dictionary” one-pager — this doubles as interview prep for funnel questions

**Done when:** every number on the dashboard traces to a named query, and you can explain in 60 seconds why stage conversion and overall win rate answer different questions.

**Interview line (honest):** “I built the definitions before the charts, because in reporting work I learned that most ‘data disagreements’ are definition disagreements. The data is synthetic; the discipline — entry/exit criteria, ageing, cohorting — is the real skill.”

## Project 3 — QA Scorecard Analytics (Weeks 5–6)

**The story:** “I simulated customer-operations QA reviews and analysed where scoring is consistent, where it drifts between reviewers, and which criteria actually predict a good interaction.” This is your differentiator: few RevOps applicants can talk QA calibration *and* show code.

**Skills proven**
- Analysis (not just reporting): description vs explanation, claim–evidence–reasoning, counterarguments
- Basic stats done honestly: averages with distributions, reviewer-vs-team deviation, agreement rates; no fake significance claims
- Python for analysis + charts; Excel cross-check of one headline number (shows you verify)
- Coaching recommendations tied to evidence, not vibes

**Deliverables**
- Synthetic QA dataset (interactions, criteria scores, reviewer, agent team, outcome) — generator script, seeded, no real interactions, no employer scorecard copied; criteria written generically by you
- `reports/qa-analytics-report.md` — executive summary, findings (e.g. strictest/most lenient reviewer, criteria with widest disagreement, score vs outcome relationship), limitations, calibration-session plan
- Charts: score distribution, reviewer deviation, criteria heatmap or bar comparison
- Link (conceptually, not by copying) to your QA Scorecard Kit: “the template scores; this project analyses”

**Done when:** the report makes at least one recommendation a QA lead could act on Monday morning, and states clearly what the synthetic data cannot prove.

**Interview line (honest):** “At Union Bank I reviewed 50–70 interactions a day with an Excel scorecard. Here I rebuilt that world synthetically to practise the analytics layer — calibration drift, criteria design — with Python. The findings are illustrative; the method is what I'd bring.”

## Project 4 — Salesforce Trailhead + Process Automation Case Study (Weeks 7–8)

**The story:** “I worked through Trailhead admin fundamentals in a free Developer Edition org, then automated one end-to-end process — lead routing and data-quality guardrails — and documented it like a consultant.”

**Skills proven**
- Salesforce basics: objects/fields, validation rules, Flow (record-triggered), assignment rules, reports/dashboards, permission awareness
- Process mapping: current-state pain → future-state flow → guardrails (the same thinking as your onboarding/offboarding automation)
- Documentation: screenshots with captions, decision log, test cases (including the failure cases)

**Deliverables**
- Trailhead profile link + badges earned *actually completed* (list them; never claim a certification you do not hold — “working towards Salesforce Administrator” stays the honest phrase until you pass)
- One built automation in a Dev org, e.g.: new Lead → validation (email/domain required) → assignment by country/segment → task created for owner → stale-lead alert. Screenshots at each step, synthetic leads only
- `reports/case-study.md` — problem, process map (simple table or diagram), build steps, test evidence, what broke and how you fixed it, what you would do next with a real org
- A short “guardrails” section connecting back to Project 1: validation rules that would have prevented the top audit findings

**Done when:** someone who has never seen your org can follow the case study and rebuild the automation.

**Interview line (honest):** “I'm currently learning Salesforce Administrator through Trailhead and a Developer Edition org — no certification yet. This case study shows a working lead-routing flow with validation rules, built and tested by me, and how I'd prevent the data problems I found in my audit project.”

---

## GitHub structure (one repo, pinned)

One repository beats four scattered ones at this stage: one link for CV/applications, one README that tells the whole story, visible commit history showing steady work.

```
revops-portfolio/
├── README.md                  ← the shop window (template below)
├── PLAN.md                    ← this plan (shows intent; update checkboxes as you go)
├── project-01-crm-data-quality-audit/
│   ├── README.md
│   ├── data/                  ← synthetic CSVs + DATA_DICTIONARY.md
│   ├── sql/                   ← numbered, commented queries
│   ├── src/                   ← generator / analysis scripts
│   └── reports/               ← audit report
├── project-02-funnel-metrics-dashboard/
├── project-03-qa-scorecard-analytics/
└── project-04-salesforce-automation-case-study/
```

**Repo name:** `revops-portfolio`. **Profile:** pin this repo; profile README one-liner — “People-ops & QA background moving into Revenue Operations. Building in public: SQL, Python, Salesforce. All portfolio data synthetic.” Add the repo link to CV and application cover notes only once Project 1 is finished (a link to an empty repo hurts; a link to one solid audit helps). LinkedIn stays untouched per your earlier decision unless you reopen it.

**Commit habit:** small, frequent commits with plain messages (“Add duplicate-account check”, “Write up funnel definitions”). Two commits a week for 8 weeks looks like a professional; one giant commit the night before an interview does not.

### Root README template

```markdown
# RevOps Portfolio — Chidimma Nancy Ibe

People operations and customer-operations QA background, moving into
Revenue Operations. Currently learning Salesforce Administrator, SQL and
Python — these projects are how I'm learning: by building.

> All data in this repository is synthetic and generated by scripts in
> each project. No employer or customer data is used anywhere.

## Projects
| Project | Question it answers | Skills | Status |
|---|---|---|---|
| 01 CRM Data Quality Audit | Can we trust this CRM data? | SQL, Python | 🔨 In progress |
| 02 Funnel Metrics Dashboard | Where does the pipeline leak? | Metric definitions, SQL, visualisation | ⏳ Planned |
| 03 QA Scorecard Analytics | Where does QA scoring drift? | Analysis, Python, calibration | ⏳ Planned |
| 04 Salesforce Automation | How do we stop bad data at the door? | Trailhead, Flow, validation rules | ⏳ Planned |

## Background
- People Operations Associate (fintech): Zoho People/Analytics, onboarding
  automation, records for 150+ employees, headcount/attrition reporting
- Quality Assurance Analyst (banking): 50–70 interaction reviews/day,
  Excel scorecards, coaching
- MSc Social Science Research / Public Policy Analysis, Tampere University

## Contact
[email you choose to publish] · Tampere, Finland · Open to RevOps
internship/trainee roles (hybrid Tampere/Helsinki or remote)
```

### Per-project README structure (use for all four)

1. **Title + one-sentence question**
2. **Why this matters** (3–4 lines, business framing)
3. **Data** — synthetic, how generated, row counts, dictionary link
4. **Method** — tools, steps, definitions
5. **Key findings** — 3–5 bullets with numbers
6. **Recommendations / what I would do next**
7. **Limitations** — what this does not prove (this section builds trust)
8. **How to reproduce** — exact commands
9. **What I learned** — 3 honest bullets

## Honesty rules for interviews and applications

- Say “learning project with synthetic data” before they ask. Volunteered honesty reads as confidence; discovered exaggeration ends candidacies.
- Never present synthetic findings as business results. Present the *method* and *judgement* as the result.
- Salesforce: “currently learning / Trailhead badges X, Y / building in a Dev org” — never “Salesforce Administrator” as a title until certified.
- SQL/Python: name exactly what you used (“SQLite joins and aggregation; Python standard library for CSV generation and checks”) rather than “proficient in Python”.
- Connect each project back to real experience (Zoho records, QA scorecards, onboarding automation, reporting) — that bridge is your unfair advantage over pure-technical applicants.
- If asked something a project didn't cover: “I haven't done that yet; here's how I'd approach it…” then reason out loud. That answer, done calmly, is itself a RevOps skill.

## Milestones & checkboxes

- [ ] Week 1: Repo created, Project 1 data generated, first 5 audit queries committed
- [ ] Week 2: Project 1 report published; repo link ready for applications
- [ ] Week 3: Funnel definitions written; dashboard queries done
- [ ] Week 4: Dashboard + readout published
- [ ] Week 5: QA synthetic data + analysis drafted
- [ ] Week 6: QA report published
- [ ] Week 7: Trailhead admin path underway; Dev org automation built
- [ ] Week 8: Case study published; root README finalised; portfolio linked on CV

## Risks & guardrails

- **Scope creep:** each project has a “done when” line. Ship at done; polish later only if time remains after the next project starts.
- **Perfectionism/procrastination:** same rule as writing coach — a submitted imperfect report beats a perfect draft. Commit early, improve in public.
- **Tool rabbit holes:** SQLite + Python standard library + Excel/Sheets are enough. No new frameworks mid-plan.
- **Data safety:** if a number, name or process detail came from a real employer, it does not go in. When in doubt, regenerate synthetically.
