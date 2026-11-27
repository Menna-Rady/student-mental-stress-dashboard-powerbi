# Privacy and publication note

This project uses mental-health-related student data, so I treated it as sensitive.

## Checks performed

- Scanned text columns for ID-like patterns: **760 matches**. These are values in the original `Student ID` column.
- Scanned text columns for email addresses: **0 matches**.
- Scanned text columns for long phone-number patterns: **0 matches**.
- Checked the original PBIX archive for credential-like text: **0 matches**.
- Checked the loaded table for missing cells, full duplicate rows and duplicate student IDs: **0 of each**.
- Checked whether records stay unique when the student ID is removed: **760 of 760 rows remain unique** across the other 19 analytic columns.
- Read the **Power Query M code** directly from the original PBIX. It promotes `Student ID` to a header, sets it to text and **keeps** it. There is no remove-column or anonymising step. The original report also used `Student ID` as a slicer on both data pages.
- Scanned the published safe PBIX archive: **0** occurrences of `Student ID`, **0** occurrences of the original table name and no student-ID-like values in the safe model.
- Verified the safe PBIX has **7 aggregate tables and 36 rows total**, with no individual response rows.

## Publishing decision

The original PBIX contains student IDs and individual mental-health-related answers. Because those answers remain unique even without the ID, the original file and the original CSV are **not published publicly**. The original files on the local computer were not changed.

**Kaggle source note:** Kaggle link: `<PASTE KAGGLE LINK HERE>`. Title: not verified. Author: not verified. License: not verified. The supplied link is a placeholder; the raw dataset was not downloaded and no raw file was added because the link cannot be resolved and redistribution terms cannot be confirmed.

This public repository contains only:

- the unchanged intro video, plus an animated GIF generated from it;
- two genuine screenshots of the two data pages from the original report;
- a privacy-safe aggregate PBIX with no IDs and no individual rows;
- a group-level aggregate CSV with counts and average stress only;
- a statistical summary CSV with correlations, p-values and the corrected threshold;
- a column dictionary with no individual responses;
- a proposed improved design folder with schema, dictionary, transformation example, analysis examples and diagrams;
- this note and the README files.

No student ID, email address, phone number, credential or individual response is included in those files. No static intro-page image is used in the README.

## How Student ID was handled

There are two different files to distinguish:

1. **Original private PBIX.** `Student ID` is present, was kept by Power Query and was used in slicers. I did not anonymise it in the original project. I did not publish that file.
2. **Published safe PBIX.** The field and the two slicers that used it were removed. The model was rebuilt from aggregate counts and averages only. The new `student_sk` in the proposed SQL design is a separate surrogate key for a private design; it is not an original ID and no row using it is published.

## Screenshots

The screenshots were exported from the original Power BI report. They show only KPI cards and charts with group-level numbers. The Student ID slicer is visible in them because they are authentic original exports. The published safe PBIX removes that slicer.

## Video

The intro video is the original video from the project folder, published unchanged. The animated GIF at the top of the README was generated from this MP4 and is the only intro visual used in the README.

## Responsible use

This dashboard is for educational analysis only. It is not a medical diagnosis and it should not be used to assess or label any person's mental health. Do not use it for clinical decisions. Group differences in this file are not evidence of cause and effect.
