# Month-End Close Checklist & Tracker

> **SAMPLE / SYNTHETIC PORTFOLIO PROJECT** — built to demonstrate method and
> skills. All data is invented; no real clients, employers or results.

**Author:** Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
**Category:** Month-End Close & Consolidation · **Tools:** Python, pandas

## Problem
Close quality depends on memory and email threads when tasks, owners and due days are not tracked in one place.

## What this project does
Close-completion dashboard with overdue escalation by phase and owner.

## Method
1. List every task with owner, phase and due day.
2. Measure completion and flag overdue items at the review point.
3. Summarise by phase for the close meeting.

## How to run
```bash
pip install -r requirements.txt
python month_end_close_checklist_automation.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data
`data/sample_data.csv` (15 rows) is fully synthetic and labelled as
such in `data/SAMPLE-DATA-NOTICE.txt`. Amounts are in AED where stated,
reflecting a UAE finance context; entities and counterparties are invented.

## Files
- `month_end_close_checklist_automation.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented
in the code and must be replaced with live policy/ERP data before any real
decision. Tax projects are estimators, not tax advice.

## Sample results (synthetic data, verified by running the code)

- Total tasks: 15
- Completed: 11
- Completion %: 73.33
- Overdue at review day 5: 2
- Owners involved: 6
- Phases: 5

Full results: `outputs/results.md`.
