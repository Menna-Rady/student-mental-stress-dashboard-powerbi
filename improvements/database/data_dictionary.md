# Data dictionary for the normalized design

This dictionary describes a **proposed normalized design**. It is based on the real columns in the original PBIX. It does not add invented survey questions or new source information.

**Kaggle source note:** Kaggle link: `<PASTE KAGGLE LINK HERE>`. Title: not verified. Author: not verified. License: not verified. The link is a placeholder, so the raw dataset was not downloaded and no raw file was added.

**Proposed improved design, not part of the original PBIX.**

## Original source table

`Student_Mental_Stress_and_Coping_Mechanisms` had 24 original columns and 760 rows. One row represented one student response. `Student ID` was unique in every row, so it was a candidate key in the original file.

## Normalized tables

### `student_response`

| Column | Type | Meaning | Constraint |
| --- | --- | --- | --- |
| student_sk | INTEGER | New surrogate key for the private proposed table. It is not the original Student ID and no row with this key is published. | Primary key |
| age | INTEGER | Age in years | 18-30 |
| gender_id | INTEGER | Link to `dim_gender` | Foreign key, not null |
| gpa | INTEGER | Grade point average as stored in the source | 0-4 |
| study_hours_per_week | INTEGER | Reported weekly study time | 0-60 |
| social_media_hours_day | INTEGER | Reported daily social media time | 0-8 |
| sleep_hours_night | INTEGER | Reported nightly sleep | 4-12 |
| exercise_hours_week | INTEGER | Reported weekly exercise | 0-10 |
| diet_quality | INTEGER | Coded answer about diet | 1-5 |
| financial_stress | INTEGER | Coded answer about money pressure | 1-5 |
| peer_pressure | INTEGER | Coded answer about peer pressure | 1-5 |
| relationship_stress | INTEGER | Coded answer about relationship pressure | 1-5 |
| mental_stress_level | INTEGER | Self-rated stress, the main measure | 1-10 |
| cognitive_distortions | INTEGER | Coded answer about thought patterns | 1-5 |
| family_support | INTEGER | Coded answer about family support | 1-5 |
| substance_use | INTEGER | Coded answer about substance use | 1-5 |
| coping_id | INTEGER | Link to `dim_coping` | Foreign key, not null |
| counseling_id | INTEGER | Link to `dim_counseling` | Foreign key, not null |
| family_history_id | INTEGER | Link to `dim_family_history` | Foreign key, not null |
| medical_condition_id | INTEGER | Link to `dim_medical_condition` | Foreign key, not null |

### Label dimensions

| Table | Key | Label column | Distinct values in the source |
| --- | --- | --- | --- |
| dim_gender | gender_id | gender_label | Male, Female, Not Specified |
| dim_coping | coping_id | coping_name | 10 coping methods |
| dim_counseling | counseling_id | attendance | Yes, No |
| dim_family_history | family_history_id | answer_label | Yes, No |
| dim_medical_condition | medical_condition_id | answer_label | Yes, No |

## Columns intentionally not copied

- **Student ID** — direct identifier. It is not published.
- **total male, total female, Not Specified, Custom** — derived helper columns in the original PBIX. They are replaced by DAX measures in the analytical model.

## Limitations

- The source does not define the direction of the 1-5 coded answers. This design preserves the original values without assuming that a higher code always means "more".
- GPA is stored as whole numbers 0-4 in the source. The design keeps that fact.
- The source does not document collection date, survey questions or consent.
- Individual rows are not published because all 760 rows remain unique even without the original ID.
