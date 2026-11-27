"""Validate the published safe aggregate and statistical CSVs."""
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data"

agg = pd.read_csv(DATA / "student_mental_stress_aggregated.csv")
stats = pd.read_csv(DATA / "statistical_summary.csv")

checks = []
checks.append(("aggregate_rows", len(agg) == 44))
checks.append(("overall_students", int(agg.loc[agg.grouping == "Overall", "students"].iloc[0]) == 760))
checks.append(("no_missing_values", int(agg.isna().sum().sum()) == 0))
checks.append(("no_duplicate_group_rows", not agg.duplicated(["grouping", "category"]).any()))
checks.append(("all_group_counts_positive", bool((agg.students > 0).all())))
checks.append(("smallest_group_at_least_60", int(agg.students.min()) >= 60))

tests = stats[stats.analysis == "Group test"]
checks.append(("eleven_group_tests", len(tests) == 11))
checks.append(("corrected_alpha", abs(float(tests.corrected_alpha.dropna().iloc[0]) - 0.00455) < 1e-9))
checks.append(("no_significant_result", bool((tests.significant == "No").all())))

for name, ok in checks:
    print(f"{'PASS' if ok else 'FAIL'}  {name}")
print("ALL_CHECKS_PASSED", all(ok for _, ok in checks))
