# Proposed improved design

**Proposed improved design, not part of the original PBIX.**

This folder documents ideas I would use if I rebuilt the project today. It is **not** a second published report, not a v2 product, and not a claim about what the original Power BI file contains. The original project remains the single flat table, helper columns and two data pages described in the [main README](../README.md).

## What is here

| Path | Contents |
| --- | --- |
| [`database/normalized_schema.sql`](database/normalized_schema.sql) | SQLite-compatible 3NF-style schema. Uses a surrogate `student_sk`, not the original `Student ID`. |
| [`database/data_dictionary.md`](database/data_dictionary.md) | Column-by-column dictionary for the proposed tables, based only on real source columns. |
| [`database/transformations/build_normalized.py`](database/transformations/build_normalized.py) | Transformation example that drops `Student ID` immediately and writes outputs only to an ignored private folder. |
| [`star-schema/README.md`](star-schema/README.md) | Star-schema grain, dimensions and measures for aggregate reporting. |
| [`analysis/validate.py`](analysis/validate.py) | Checks the already-published aggregate and statistical CSVs. |
| [`analysis/insights.py`](analysis/insights.py) | Prints responsible group-level insights from the safe published CSV. |
| [`diagrams/`](diagrams) | `All-Diagrams.drawio` plus eight single-page `.drawio` sources, each with a rendered `.png` and `.svg`. |
| [`diagrams/NOTATION-CHECKLIST.md`](diagrams/NOTATION-CHECKLIST.md) | Course notation rules checked against the lecture slides. |
| [`diagrams/AUDIT.md`](diagrams/AUDIT.md) | What was wrong in the earlier diagrams and how each was redrawn. |

## Privacy rules

- No original `Student ID`, individual response row, email, phone number or credential is published here.
- The normalized `student_response` table is an **individual-level private design**. If the transformation script is run, its outputs go to `improvements/data/normalized_private/`, which is ignored by Git.
- Published analysis uses only `data/student_mental_stress_aggregated.csv` and `data/statistical_summary.csv` in the repository root.
- The surrogate `student_sk` is a new private key. It is not a published identifier and is not derived from the original ID.
- **Kaggle source note:** Kaggle link: `<PASTE KAGGLE LINK HERE>`. Title: not verified. Author: not verified. License: not verified. The link is a placeholder, so the raw dataset was not downloaded and no raw file was added.

## Diagrams

Each diagram below is a proposed design artefact, shown in the [main README](../README.md#13-proposed-improved-design-diagrams). The symbols follow [`diagrams/NOTATION-CHECKLIST.md`](diagrams/NOTATION-CHECKLIST.md); corrections are recorded in [`diagrams/AUDIT.md`](diagrams/AUDIT.md).

| Diagram | Source | Rendered |
| --- | --- | --- |
| DFD Context | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [dfd-context.drawio](diagrams/dfd-context.drawio) | [PNG](diagrams/dfd-context/dfd-context.png) · [SVG](diagrams/dfd-context/dfd-context.svg) |
| DFD Level 0 | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [dfd-level-0.drawio](diagrams/dfd-level-0.drawio) | [PNG](diagrams/dfd-level-0/dfd-level-0.png) · [SVG](diagrams/dfd-level-0/dfd-level-0.svg) |
| DFD Level 1 | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [dfd-level-1.drawio](diagrams/dfd-level-1.drawio) | [PNG](diagrams/dfd-level-1/dfd-level-1.png) · [SVG](diagrams/dfd-level-1/dfd-level-1.svg) |
| Star Schema | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [star-schema.drawio](diagrams/star-schema.drawio) | [PNG](diagrams/star-schema/star-schema.png) · [SVG](diagrams/star-schema/star-schema.svg) |
| Use Case | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [use-case.drawio](diagrams/use-case.drawio) | [PNG](diagrams/use-case/use-case.png) · [SVG](diagrams/use-case/use-case.svg) |
| Class | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [class-diagram.drawio](diagrams/class-diagram.drawio) | [PNG](diagrams/class-diagram/class-diagram.png) · [SVG](diagrams/class-diagram/class-diagram.svg) |
| Activity | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [activity-diagram.drawio](diagrams/activity-diagram.drawio) | [PNG](diagrams/activity-diagram/activity-diagram.png) · [SVG](diagrams/activity-diagram/activity-diagram.svg) |
| ERD | [All-Diagrams.drawio](diagrams/All-Diagrams.drawio) · [erd.drawio](diagrams/erd.drawio) | [PNG](diagrams/erd/erd.png) · [SVG](diagrams/erd/erd.svg) |
