# Month-End Close Checklist & Tracker

**Close-completion dashboard with overdue escalation by phase and owner.**

By **Kabilan Ramachandran** — FP&A Analyst / Senior Accountant · MSc Business Analysis · CIMA in progress (Management Case Study level) · 7+ years UAE & Sri Lanka finance
Category: Month-End Close & Consolidation · Tools: Python, pandas

![Month-End Close Checklist & Tracker — dashboard summary from sample data](outputs/dashboard.png)
*Dashboard computed from this project's synthetic sample data by running the code — KPI cards, chart and detail view. Not real company results.*

![Month-End Close Checklist & Tracker — chart from sample data](outputs/chart.png)
*Chart computed from this project's synthetic sample data by running the code — not real company results.*

## Headline results (sample data)

| Metric | Sample value |
|---|---:|
| Total tasks | 15 |
| Completed | 11 |
| Completion % | 73.33% |
| Overdue at review day 5 | 2 |
| Owners involved | 6 |
| Phases | 5 |

> **Insight:** Completion is 73.3% with 2 overdue item(s) at the review point.

## The business problem
Close quality depends on memory and email threads when tasks, owners and due days are not tracked in one place.

## How it works
1. List every task with owner, phase and due day.
2. Measure completion and flag overdue items at the review point.
3. Summarise by phase for the close meeting.

## What this shows — hire me for
This project demonstrates group reporting across multiple entities — and FX revaluation and elimination controls that stand up to audit. The method transfers directly to live ERP/reporting data; the sample dataset is only there so you can verify the logic yourself.

Want this built on your data? See my services and contact options: **[https://kabilanramachandran.github.io/](https://kabilanramachandran.github.io/)**

## Run it yourself
```bash
pip install -r requirements.txt
python month_end_close_checklist_automation.py
```
Outputs are written to `outputs/results.md` and `outputs/summary.csv`.
The committed outputs were produced by actually running this code on the
sample dataset — re-running reproduces them exactly (deterministic data).

## Sample data & honesty note
> **Sample / synthetic portfolio project.** `data/sample_data.csv` (15 rows) is invented and labelled in `data/SAMPLE-DATA-NOTICE.txt`; every number above was produced by actually running this code on that dataset. No real clients, employers or results are claimed. Amounts are in AED where stated, reflecting a UAE finance context.

## Files
- `month_end_close_checklist_automation.py` — analysis code (runnable)
- `data/sample_data.csv` — synthetic sample dataset
- `outputs/results.md` — computed headline metrics and interpretation
- `outputs/summary.csv` — full computed detail
- `outputs/chart.png` — chart rendered from the computed sample outputs

## Skills shown
Month-end close, Reconciliations, Consolidation, IFRS awareness · Python, pandas

## Limitations
Sample data and simplified rules: thresholds, rates and weights are documented in the code and must be replaced with live policy/ERP data before any real decision. Tax projects are estimators, not tax advice.

---
Related projects: [bank-reconciliation-automation](https://github.com/kabilanramachandran/bank-reconciliation-automation) · [balance-sheet-reconciliation-tracker](https://github.com/kabilanramachandran/balance-sheet-reconciliation-tracker)
