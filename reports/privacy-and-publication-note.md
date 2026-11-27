# Privacy and publication note

This project uses mental-health-related student data, so I treated it as sensitive.

## Checks performed

- Scanned text columns for ID-like patterns: **760 matches**. These are values in the original `Student ID` column.
- Scanned text columns for email addresses: **0 matches**.
- Scanned text columns for long phone-number patterns: **0 matches**.
- Checked the original PBIX archive for credential-like text: **0 matches**.
- Checked the loaded table for missing cells, full duplicate rows and duplicate student IDs: **0 of each**.
- Checked whether records stay unique when the student ID is removed: **760 of 760 rows remain unique** across the other 19 analytic columns.

## Publishing decision

The original PBIX contains student IDs and individual mental-health-related answers. Because those answers remain unique even without the ID, the original file and the original CSV are **not published publicly**. The original files on the local computer were not changed.

This public repository contains only:

- the real intro video, unchanged;
- two genuine screenshots of the two data pages;
- a group-level aggregate CSV with counts and average stress only;
- a column dictionary with no individual responses;
- this note.

No student ID, email address, phone number or individual answer is included in those files.

## Screenshots

The screenshots were exported from the original Power BI report. They show only KPI cards and charts with group-level numbers. No slicer value names an individual student.

## Video

The intro video is the original video from the project folder. It is published unchanged.

## Responsible use

This dashboard is for educational analysis only. It is not a medical diagnosis and it should not be used to assess or label any person's mental health. Do not use it for clinical decisions.
