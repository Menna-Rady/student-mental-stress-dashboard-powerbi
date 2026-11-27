# Power BI files

## Privacy-safe copy

[`student-mental-stress-dashboard-safe.pbix`](student-mental-stress-dashboard-safe.pbix) is a **privacy-safe aggregate copy** of the report. It is the only PBIX published in this repository.

What was removed or changed:

- `Student ID` is not present in any model table or visual.
- Both Student ID slicers from the original report were removed.
- All 760 individual-level rows were replaced by **36 aggregate rows** across seven tables: `SafeKPI`, `SafeGender`, `SafeCoping`, `SafeCounseling`, `SafeFamilyHistory`, `SafeAge` and `SafeGPA`.
- The safe file does not reference the private source CSV and contains no original student codes.

**Kaggle source note:** Kaggle link: `<PASTE KAGGLE LINK HERE>`. Title: not verified. Author: not verified. License: not verified. The link is a placeholder, so the raw dataset was not downloaded and no raw file was added.

What was kept:

- The three original pages: **INTROPAGE**, **Page 1** and **Page2**.
- The original page size, layout, colours, images, cards, gauges, charts and remaining slicers: **65 visuals** in total.
- The same group-level numbers shown in the genuine screenshots.

The two original Page 1 and Page2 screenshots still show the Student ID slicers because they were exported from the original report before this safe copy was made.

## Verification performed

- Structural check passed: valid PBIX, 3 pages, 65 visuals, 7 imported tables, 36 total rows, no measures, no relationships, no orphaned references and all registered resources consistent.
- A byte-level scan of the safe PBIX found **0** occurrences of `Student ID` and **0** occurrences of the original table name.
- The value scan found no student-ID-like values in the safe model.
- The file was **opened in Power BI Desktop** and the three pages loaded with no error or warning messages detected in the Desktop window.

Because the model contains pre-calculated aggregates, it should be treated as a presentation copy, not a refreshable copy of the private source data.

## Original file

The original `UNI Project.pbix` is **not published** here. It contains student IDs and individual mental-health-related answers. All 760 rows remain unique even when the ID is removed, so the original file and original CSV are not safe to publish.

The genuine dashboard screenshots are in [`../screenshots`](../screenshots). The group-level data that supports the main README is in [`../data`](../data).

Full details are in the [privacy and publication note](../reports/privacy-and-publication-note.md).
