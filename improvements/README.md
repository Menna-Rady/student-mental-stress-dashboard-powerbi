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
| [`diagrams/`](diagrams) | Seven diagrams, each with a `.mmd` source plus rendered `.png` and `.svg`. |

## Privacy rules

- No original `Student ID`, individual response row, email, phone number or credential is published here.
- The normalized `student_response` table is an **individual-level private design**. If the transformation script is run, its outputs go to `improvements/data/normalized_private/`, which is ignored by Git.
- Published analysis uses only `data/student_mental_stress_aggregated.csv` and `data/statistical_summary.csv` in the repository root.
- The surrogate `student_sk` is a new private key. It is not a published identifier and is not derived from the original ID.

## Diagrams

Each diagram below is a proposed design artefact, shown in the [main README](../README.md#13-proposed-improved-design-diagrams).

| Diagram | Source | Rendered |
| --- | --- | --- |
| Star Schema | [MMD](diagrams/star-schema/star-schema.mmd) | [PNG](diagrams/star-schema/star-schema.png) · [SVG](diagrams/star-schema/star-schema.svg) |
| Use Case | [MMD](diagrams/use-case/use-case.mmd) | [PNG](diagrams/use-case/use-case.png) · [SVG](diagrams/use-case/use-case.svg) |
| DFD Level 0 | [MMD](diagrams/dfd-level-0/dfd-level-0.mmd) | [PNG](diagrams/dfd-level-0/dfd-level-0.png) · [SVG](diagrams/dfd-level-0/dfd-level-0.svg) |
| DFD Level 1 | [MMD](diagrams/dfd-level-1/dfd-level-1.mmd) | [PNG](diagrams/dfd-level-1/dfd-level-1.png) · [SVG](diagrams/dfd-level-1/dfd-level-1.svg) |
| Class | [MMD](diagrams/class-diagram/class-diagram.mmd) | [PNG](diagrams/class-diagram/class-diagram.png) · [SVG](diagrams/class-diagram/class-diagram.svg) |
| Activity | [MMD](diagrams/activity-diagram/activity-diagram.mmd) | [PNG](diagrams/activity-diagram/activity-diagram.png) · [SVG](diagrams/activity-diagram/activity-diagram.svg) |
| ERD | [MMD](diagrams/erd/erd.mmd) | [PNG](diagrams/erd/erd.png) · [SVG](diagrams/erd/erd.svg) |
