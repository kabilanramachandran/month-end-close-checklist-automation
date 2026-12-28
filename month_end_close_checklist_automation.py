#!/usr/bin/env python3
"""Month-End Close Checklist & Tracker

SAMPLE / SYNTHETIC PORTFOLIO PROJECT — all data is invented for demonstration.
No real clients, employers, transactions or results are represented.

Author: Kabilan Ramachandran — FP&A Analyst / Senior Accountant | MSc Business Analysis | CIMA in progress (Management Case Study level) | Dubai/UAE & Sri Lanka finance experience
Run:    python month_end_close_checklist_automation.py
Output: outputs/results.md and outputs/summary.csv
"""
import math
import re
from pathlib import Path

import pandas as pd

BASE = Path(__file__).resolve().parent
DATA_FILE = BASE / "data" / "sample_data.csv"


def load_data() -> pd.DataFrame:
    """Load the synthetic sample dataset shipped with this project."""
    return pd.read_csv(DATA_FILE)


def write_outputs(metrics: dict, summary: pd.DataFrame, notes: list) -> None:
    out = BASE / "outputs"
    out.mkdir(exist_ok=True)
    lines = ["# Results — Month-End Close Checklist & Tracker", "",
             "> SAMPLE / SYNTHETIC DATA — computed by running the code on the",
             "> invented dataset in `data/sample_data.csv`. Not real company results.", "",
             "## Headline metrics", ""]
    for key, value in metrics.items():
        lines.append(f"- **{key}:** {value}")
    lines += ["", "## Interpretation", ""] + [f"- {n}" if not n.startswith("-") else n for n in notes]
    lines += ["", "Full detail: `outputs/summary.csv`.", ""]
    (out / "results.md").write_text("\n".join(lines), encoding="utf-8")
    summary.to_csv(out / "summary.csv", index=False)
    for key, value in metrics.items():
        print(f"{key}: {value}")


def analyse_month_end_close_checklist_automation():
    df = load_data()

    df["is_done"] = df["status"].str.lower().isin(["done", "complete", "completed", "passed"])
    df["is_overdue"] = (~df["is_done"]) & (df["due_day"] < 5)
    by_phase = df.groupby("phase").agg(tasks=("task", "count"), done=("is_done", "sum"),
                                       overdue=("is_overdue", "sum")).reset_index()
    by_phase["completion_pct"] = by_phase["done"] / by_phase["tasks"] * 100
    metrics = {
        "Total tasks": int(len(df)),
        "Completed": int(df["is_done"].sum()),
        "Completion %": round(float(df["is_done"].mean() * 100), 2),
        "Overdue at review day 5": int(df["is_overdue"].sum()),
        "Owners involved": int(df["owner"].nunique()),
        "Phases": int(df["phase"].nunique()),
        "Longest task (hours)": round(float(df["duration_hrs"].max()), 2),
        "Total effort (hours)": round(float(df["duration_hrs"].sum()), 2),
    }
    summary = by_phase.round(2)
    overdue = df[df["is_overdue"]].sort_values("due_day")
    notes = [f"Completion is {metrics['Completion %']:.1f}% with {metrics['Overdue at review day 5']} overdue item(s) at the review point."]
    for _, r in overdue.head(5).iterrows():
        notes.append(f"- Overdue: {r['task']} (owner {r['owner']}, due day {int(r['due_day'])}, phase {r['phase']}).")
    notes.append("Escalation rule used here: anything incomplete past its due day is flagged, regardless of phase.")

    summary = summary.rename(columns={'tasks': 'close_tasks', 'done': 'tasks_done', 'overdue': 'tasks_overdue'})
    return metrics, summary, notes


if __name__ == "__main__":
    _metrics, _summary, _notes = analyse_month_end_close_checklist_automation()
    write_outputs(_metrics, _summary, _notes)
