# Proposed star schema

**Proposed improved design, not part of the original PBIX.**

The original report used one flat table with 760 rows, 24 columns, no relationships and no DAX measures. The model below is a proposal for a safer, easier-to-extend aggregate report. It does not exist in the published Power BI file.

**Kaggle source note:** Kaggle link: `<PASTE KAGGLE LINK HERE>`. Title: not verified. Author: not verified. License: not verified. The link is a placeholder, so the raw dataset was not downloaded and no raw file was added.

## Grain

One row in `FACT_SURVEY_AGGREGATE` represents **one reported group**, not one student. The public groups are the rows in [`data/student_mental_stress_aggregated.csv`](../../data/student_mental_stress_aggregated.csv): overall, gender, age group, coping mechanism, counseling attendance, family history, medical condition, sleep band, study band, exercise band, social media band and substance use.

## Fact columns

| Column | Meaning |
| --- | --- |
| `gender_key`, `coping_key`, `counseling_key`, `sleep_band_key`, `age_group_key`, `substance_use_key` | Foreign keys to the small dimensions used for that group. A group that is not split by a dimension uses an "All" member. |
| `students` | Count of students in the group. Smallest published group is 60; no row names an individual. |
| `avg_stress` | Mean of `Mental Stress Level` for the group, on the original 1-10 scale. |

## Dimensions

| Dimension | Example members | Source of labels |
| --- | --- | --- |
| `DIM_GENDER` | Female, Male, Not Specified | Values present in the source after the original cleanup. |
| `DIM_COPING` | Reading, Travelling, Yoga, and the other 7 methods | The 10 values in `Stress Coping Mechanisms`. |
| `DIM_COUNSELING` | Yes, No | `Counseling Attendance`. |
| `DIM_SLEEP_BAND` | 4-6 h, 7-8 h, 9-10 h, 11-12 h | Bands created for the published aggregate. |
| `DIM_AGE_GROUP` | 18-21, 22-25, 26-30 | Bands created for the published aggregate. |
| `DIM_SUBSTANCE_USE` | 1, 2, 3, 4, 5 | Original coded answer. Direction is not documented. |

## Measures I would add

- **Students** = `SUM(FACT_SURVEY_AGGREGATE[students])`
- **Average stress** = `DIVIDE(SUMX(FACT_SURVEY_AGGREGATE, [students] * [avg_stress]), [Students])`

The second measure is a weighted mean. Simply averaging `avg_stress` across unequal groups would be wrong. Published values are rounded to two decimals, so recomputed totals may differ slightly from the original 5.36 overall mean.

## What this replaces

The original helper columns `total male`, `total female`, `Not Specified` and `Custom` acted as counters because DAX measures were not used yet. In this proposed model, counts and averages come from measures, and repeated labels come from dimensions. That is a design improvement, not a change to the original PBIX.

See [All-Diagrams.drawio](../diagrams/All-Diagrams.drawio), the single-page [star-schema.drawio](../diagrams/star-schema.drawio), the [PNG](../diagrams/star-schema/star-schema.png) and the [SVG](../diagrams/star-schema/star-schema.svg). The [ERD](../../README.md#138-entity-relationship-diagram) shows the related private normalized design.
