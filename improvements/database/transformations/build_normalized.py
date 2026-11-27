"""Build the proposed normalized tables from a private local source.

The script never prints or saves the original Student ID. Output goes to
`improvements/data/normalized_private/`, which is ignored by Git and is not
published. Proposed improved design, not part of the original PBIX.
"""
import os
from pathlib import Path

import pandas as pd
from pbixray import PBIXRay

# The private PBIX path is supplied locally; it is never written to this repo.
SRC = Path(os.environ.get("PRIVATE_PBIX_PATH", "UNI Project.pbix"))
ROOT = Path(__file__).resolve().parents[2]
PRIVATE = ROOT / "data" / "normalized_private"
PRIVATE.mkdir(parents=True, exist_ok=True)

TABLE = "Student_Mental_Stress_and_Coping_Mechanisms"
df = PBIXRay(str(SRC)).get_table(TABLE)

# Rename for readable proposed names. The original Student ID is dropped immediately.
rename = {
    "Family Support  ": "family_support",
    "Academic Performance (GPA)": "gpa",
    "Study Hours Per Week": "study_hours_per_week",
    "Social Media Usage (Hours per day)": "social_media_hours_day",
    "Sleep Duration (Hours per night)": "sleep_hours_night",
    "Physical Exercise (Hours per week)": "exercise_hours_week",
    "Diet Quality": "diet_quality",
    "Financial Stress": "financial_stress",
    "Peer Pressure": "peer_pressure",
    "Relationship Stress": "relationship_stress",
    "Mental Stress Level": "mental_stress_level",
    "Cognitive Distortions": "cognitive_distortions",
    "Substance Use": "substance_use",
    "Stress Coping Mechanisms": "coping_name",
    "Counseling Attendance": "attendance",
    "Family Mental Health History": "family_history_label",
    "Medical Condition": "medical_condition_label",
    "Gender": "gender_label",
}
work = df.rename(columns=rename).drop(columns=["Student ID"])


def make_dim(source_col, id_col, label_col, out_name):
    labels = sorted(work[source_col].astype(str).unique().tolist())
    dim = pd.DataFrame({id_col: range(1, len(labels) + 1), label_col: labels})
    dim.to_csv(PRIVATE / out_name, index=False, encoding="utf-8")
    mapping = dict(zip(labels, dim[id_col]))
    return work[source_col].astype(str).map(mapping), dim


gender_key, _ = make_dim("gender_label", "gender_id", "gender_label", "dim_gender.csv")
coping_key, _ = make_dim("coping_name", "coping_id", "coping_name", "dim_coping.csv")
counseling_key, _ = make_dim("attendance", "counseling_id", "attendance", "dim_counseling.csv")
history_key, _ = make_dim("family_history_label", "family_history_id", "answer_label", "dim_family_history.csv")
medical_key, _ = make_dim("medical_condition_label", "medical_condition_id", "answer_label", "dim_medical_condition.csv")

fact = pd.DataFrame({
    "student_sk": range(1, len(work) + 1),
    "age": work["Age"],
    "gender_id": gender_key,
    "gpa": work["gpa"],
    "study_hours_per_week": work["study_hours_per_week"],
    "social_media_hours_day": work["social_media_hours_day"],
    "sleep_hours_night": work["sleep_hours_night"],
    "exercise_hours_week": work["exercise_hours_week"],
    "diet_quality": work["diet_quality"],
    "financial_stress": work["financial_stress"],
    "peer_pressure": work["peer_pressure"],
    "relationship_stress": work["relationship_stress"],
    "mental_stress_level": work["mental_stress_level"],
    "cognitive_distortions": work["cognitive_distortions"],
    "family_support": work["family_support"],
    "substance_use": work["substance_use"],
    "coping_id": coping_key,
    "counseling_id": counseling_key,
    "family_history_id": history_key,
    "medical_condition_id": medical_key,
})
fact.to_csv(PRIVATE / "student_response.csv", index=False, encoding="utf-8")

print("source_rows:", len(df))
print("normalized_rows:", len(fact))
print("student_sk_unique:", fact["student_sk"].is_unique)
print("foreign_key_nulls:", int(fact[["gender_id", "coping_id", "counseling_id", "family_history_id", "medical_condition_id"]].isna().sum().sum()))
print("student_id_written:", False)
