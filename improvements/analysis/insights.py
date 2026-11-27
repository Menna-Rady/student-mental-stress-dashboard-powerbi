"""Print responsible group-level insights from the safe published data.

Uses only aggregate CSVs. No individual response is read or printed.
"""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
agg = pd.read_csv(ROOT / "data" / "student_mental_stress_aggregated.csv")

overall = agg[agg.grouping == "Overall"].iloc[0]
print(f"Students: {int(overall.students)} | average stress: {overall.avg_stress:.2f} / 10")

coping = agg[agg.grouping == "Coping Mechanism"].sort_values("avg_stress", ascending=False)
print("\nAverage stress by coping method")
for _, r in coping.iterrows():
    print(f"  {r.category:26s} {r.avg_stress:4.2f}  (n={int(r.students)})")

counseling = agg[agg.grouping == "Counseling Attendance"]
print("\nCounseling attendance")
for _, r in counseling.iterrows():
    print(f"  {r.category:4s} stress {r.avg_stress:4.2f}  (n={int(r.students)})")

sleep = agg[agg.grouping == "Sleep Band"]
print("\nSleep bands")
for _, r in sleep.iterrows():
    print(f"  {r.category:8s} stress {r.avg_stress:4.2f}  (n={int(r.students)})")

print("\nReminder: these are group averages from observational data. They do not prove cause.")
