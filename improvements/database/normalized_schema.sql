-- Proposed normalized relational design for the Student Mental Stress Dashboard.
-- SQLite-compatible syntax so the script can be tested with Python sqlite3.
-- Proposed improved design, not part of the original PBIX.

PRAGMA foreign_keys = ON;

CREATE TABLE dim_gender (
    gender_id   INTEGER PRIMARY KEY,
    gender_label TEXT NOT NULL UNIQUE
);

CREATE TABLE dim_coping (
    coping_id   INTEGER PRIMARY KEY,
    coping_name TEXT NOT NULL UNIQUE
);

CREATE TABLE dim_counseling (
    counseling_id INTEGER PRIMARY KEY,
    attendance    TEXT NOT NULL UNIQUE CHECK (attendance IN ('Yes', 'No'))
);

CREATE TABLE dim_family_history (
    family_history_id INTEGER PRIMARY KEY,
    answer_label      TEXT NOT NULL UNIQUE CHECK (answer_label IN ('Yes', 'No'))
);

CREATE TABLE dim_medical_condition (
    medical_condition_id INTEGER PRIMARY KEY,
    answer_label         TEXT NOT NULL UNIQUE CHECK (answer_label IN ('Yes', 'No'))
);

CREATE TABLE student_response (
    student_sk                INTEGER PRIMARY KEY,
    age                       INTEGER NOT NULL CHECK (age BETWEEN 18 AND 30),
    gender_id                 INTEGER NOT NULL REFERENCES dim_gender(gender_id),
    gpa                       INTEGER NOT NULL CHECK (gpa BETWEEN 0 AND 4),
    study_hours_per_week      INTEGER NOT NULL CHECK (study_hours_per_week BETWEEN 0 AND 60),
    social_media_hours_day    INTEGER NOT NULL CHECK (social_media_hours_day BETWEEN 0 AND 8),
    sleep_hours_night         INTEGER NOT NULL CHECK (sleep_hours_night BETWEEN 4 AND 12),
    exercise_hours_week       INTEGER NOT NULL CHECK (exercise_hours_week BETWEEN 0 AND 10),
    diet_quality              INTEGER NOT NULL CHECK (diet_quality BETWEEN 1 AND 5),
    financial_stress          INTEGER NOT NULL CHECK (financial_stress BETWEEN 1 AND 5),
    peer_pressure             INTEGER NOT NULL CHECK (peer_pressure BETWEEN 1 AND 5),
    relationship_stress       INTEGER NOT NULL CHECK (relationship_stress BETWEEN 1 AND 5),
    mental_stress_level       INTEGER NOT NULL CHECK (mental_stress_level BETWEEN 1 AND 10),
    cognitive_distortions     INTEGER NOT NULL CHECK (cognitive_distortions BETWEEN 1 AND 5),
    family_support            INTEGER NOT NULL CHECK (family_support BETWEEN 1 AND 5),
    substance_use             INTEGER NOT NULL CHECK (substance_use BETWEEN 1 AND 5),
    coping_id                 INTEGER NOT NULL REFERENCES dim_coping(coping_id),
    counseling_id             INTEGER NOT NULL REFERENCES dim_counseling(counseling_id),
    family_history_id         INTEGER NOT NULL REFERENCES dim_family_history(family_history_id),
    medical_condition_id      INTEGER NOT NULL REFERENCES dim_medical_condition(medical_condition_id)
);

CREATE INDEX idx_student_gender ON student_response(gender_id);
CREATE INDEX idx_student_coping ON student_response(coping_id);
CREATE INDEX idx_student_counseling ON student_response(counseling_id);
