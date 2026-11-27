<div align="center">
  <h1>Student Mental Stress Dashboard</h1>
  <p><em>A first Power BI project about student mental stress and coping</em></p>
  <p>Capital University in Cairo, Egypt</p>
  <p><a href="video/project-intro.mp4"><strong>▶ Watch the project intro video (MP4)</strong></a></p>
</div>

---

## Contents

1. [Project Introduction](#1-project-introduction)
2. [Project Background](#2-project-background)
3. [Why I Built This Project](#3-why-i-built-this-project)
4. [About the Dataset](#4-about-the-dataset)
5. [Data Preparation](#5-data-preparation)
6. [Data Modeling](#6-data-modeling)
7. [Dashboard Preview](#7-dashboard-preview)
8. [Dashboard Pages Explained](#8-dashboard-pages-explained)
9. [Key Insights](#9-key-insights)
10. [Recommendations](#10-recommendations)
11. [What I Learned](#11-what-i-learned)
12. [Tools & Technologies](#12-tools--technologies)

---

## 1. Project Introduction

This repository presents my **first Power BI project**. It is an interactive report about mental stress among students at Capital University in Cairo, Egypt.

The project looks at one question in a simple way: **how do students rate their stress, and what patterns can we see in the data?** The report has two data pages with KPI cards, gauges, charts and slicers.

The introduction is a **video only**. There is no static intro page image in this presentation. You can watch the video at the top of this page or open [`video/project-intro.mp4`](video/project-intro.mp4) directly.

The two images in this README are real exports of the two dashboard pages. They were captured from the original Power BI project.

---

## 2. Project Background

The project studies **student mental stress** at Capital University in Cairo, Egypt. It focuses on understanding stress through data analysis.

The Power BI file contains one table with **760 rows and 24 original columns**. I describe this as the data used in the report. I do **not** claim that this is a full survey method, a sample size from a study, or a set of survey questions designed by me. The PBIX does not say who collected the data, when it was collected, or how consent was handled.

The main measure is the column **Mental Stress Level**, a self-rated score from **1 to 10** with an average of **5.36**. Other columns describe age, gender, study time, sleep, coping methods, counseling attendance and several coded answers.

Because the topic is sensitive, the original file with student IDs is **not published here**. See the [privacy note](reports/privacy-and-publication-note.md).

---

## 3. Why I Built This Project

I built this report about **one month after I started learning Power BI**. It was my first complete project.

At that time, I was still learning the basics: pages, slicers, cards, gauges, charts and a custom video visual. I wanted to put everything I had learned into one report that felt calm and clear. I used a deep navy, muted blue and warm cream colour style.

I also wanted to practise explaining data, not only building visuals. That is why this README explains the columns, the choices I made and the limits of the analysis.

---

## 4. About the Dataset

The data is stored in one table called `Student_Mental_Stress_and_Coping_Mechanisms`. It has **760 rows**, **24 original columns**, **0 missing cells**, **0 full duplicate rows** and **0 duplicate student IDs**.

The file has no data dictionary. The meanings below are based on the column names and the values stored in the PBIX. Several columns are coded answers from 1 to 5. The file does not explain the direction of those codes, so I do not assume that a higher number always means "more" of something.

A full machine-readable version is in [`data/column_dictionary.csv`](data/column_dictionary.csv).

**Demographics**

| Column | What it means | Values seen | Average or most common |
| --- | --- | --- | --- |
| Student ID | Code for one row. Not published. | 760 unique codes | Not shown |
| Age | Age in years | 18-30 | 23.92 |
| Gender | Gender label in the survey | Male, Female, Not Specified | Male (353) |

**Lifestyle**

| Column | What it means | Values seen | Average or most common |
| --- | --- | --- | --- |
| Academic Performance (GPA) | Grade point average, stored as a whole number | 0-4 | 2.00 |
| Study Hours Per Week | Reported study time each week | 0-60 | 29.13 |
| Social Media Usage (Hours per day) | Reported social media time each day | 0-8 | 4.23 |
| Sleep Duration (Hours per night) | Reported sleep time each night | 4-12 | 8.09 |
| Physical Exercise (Hours per week) | Reported exercise time each week | 0-10 | 4.93 |
| Diet Quality | Coded answer about diet | 1-5 | 3.04 |

**Stress factors**

| Column | What it means | Values seen | Average or most common |
| --- | --- | --- | --- |
| Financial Stress | Coded answer about money pressure | 1-5 | 3.02 |
| Peer Pressure | Coded answer about peer pressure | 1-5 | 2.98 |
| Relationship Stress | Coded answer about relationship pressure | 1-5 | 2.96 |
| Mental Stress Level | Self-rated stress; the main measure | 1-10 | 5.36 |
| Cognitive Distortions | Coded answer about thought patterns | 1-5 | 3.01 |

**Support and coping**

| Column | What it means | Values seen | Average or most common |
| --- | --- | --- | --- |
| Family Support  | Coded answer about family support | 1-5 | 2.97 |
| Counseling Attendance | Whether counseling was attended | Yes / No | No (387) |
| Stress Coping Mechanisms | Main coping method named | 10 choices | Reading (91) |

**Health**

| Column | What it means | Values seen | Average or most common |
| --- | --- | --- | --- |
| Medical Condition | Yes/No answer about a medical condition | Yes / No | No (407) |
| Family Mental Health History | Yes/No answer about family history | Yes / No | Yes (384) |
| Substance Use | Coded answer about substance use | 1-5 | 3.00 |

**Helper columns added in Power Query**

| Column | What it means |
| --- | --- |
| total male | 1 for Male rows, otherwise 0 |
| total female | 1 for Female rows, otherwise 0 |
| Not Specified | 1 for Not Specified rows, otherwise 0 |
| Custom | Counter column, equal to 1 on every row |

These four columns copy Gender or act as a counter. They helped me build cards and charts without DAX measures at that time.

**What the data can and cannot support**

- It can show averages, counts and differences between groups in this file.
- It cannot show change over time, because there is only one answer per row.
- It cannot prove cause and effect.
- It does not describe how the data was collected or whether students agreed to share it.

---

## 5. Data Preparation

All preparation steps below are verifiable in the Power Query code inside the PBIX.

1. The original source was a CSV file with **20 columns**.
2. The first row was promoted to column headers.
3. Data types were set: numbers for numeric answers and text for labels.
4. Six gender labels were replaced with one label, **Not Specified**: Genderfluid, Agender, Bigender, Polygender, Genderqueer and Non-binary.
5. Four helper columns were added: `total male`, `total female`, `Not Specified` and `Custom`.
6. The helper columns were set to whole-number types.

I also checked the loaded model: there were **0 missing cells**, **0 full duplicate rows** and **0 duplicate student IDs**.

No other cleaning is claimed. The published [`data/student_mental_stress_aggregated.csv`](data/student_mental_stress_aggregated.csv) was created later, outside Power BI, as a **safe aggregate** for this repository. It contains group counts and averages only.

---

## 6. Data Modeling

The original PBIX uses **one flat table**. It has:

- **1 table** with 760 rows and 24 original columns.
- **0 relationships**.
- **0 DAX measures**.
- **0 calculated columns**.
- **3 pages**: INTROPAGE, Page 1 and Page2.

A **flat table** is one wide list. Every row repeats the same kinds of information. It is easy to start with, but repeated values can make changes harder.

**Normalization** is a data-design idea. It means splitting a wide list into smaller tables, each about one thing, and joining them with keys. It reduces repeated information. It is **not** a mandatory Power Query rule just because data starts in one sheet.

A **star schema** is a common analytics design. One fact table holds the numbers we analyse, and small dimension tables hold labels such as student, coping method or health answer.

I did **not** build a star schema in the original project. I kept the flat table and used helper columns. The diagram below is a **proposed future star schema**. It is not part of the original PBIX.

```mermaid
erDiagram
    FACT_SURVEY ||--o| DIM_STUDENT : "answered by"
    FACT_SURVEY ||--o| DIM_COPING : "uses"
    FACT_SURVEY ||--o| DIM_HEALTH : "records"
    FACT_SURVEY ||--o| DIM_COUNSELING : "attends"

    FACT_SURVEY {
        int answer_id PK
        int student_id FK
        int coping_id FK
        int health_id FK
        int counseling_id FK
        int mental_stress_level
        int gpa
        int sleep_hours
    }
    DIM_STUDENT {
        int student_id PK
        int age
        string gender
    }
    DIM_COPING {
        int coping_id PK
        string coping_name
    }
    DIM_HEALTH {
        int health_id PK
        string medical_condition
        string family_mental_health_history
        int substance_use
    }
    DIM_COUNSELING {
        int counseling_id PK
        string attendance
    }
```

This is a proposed future model only. The published project does not contain these tables or relationships.

---

## 7. Dashboard Preview

The presentation uses the **actual intro video** at the top of this page. No intro screenshot, static cover image or duplicate cover image is used.

The dashboard has two data pages. Each page has its own real screenshot below. The screenshots were exported from Power BI Desktop with all charts and cards visible.

- [`video/project-intro.mp4`](video/project-intro.mp4) — original intro video.
- [`screenshots/dashboard-page-01.png`](screenshots/dashboard-page-01.png) — full Page 1.
- [`screenshots/dashboard-page-02.png`](screenshots/dashboard-page-02.png) — full Page2.

---

## 8. Dashboard Pages Explained

### Page 1 — Stress, coping and daily habits

![Full screenshot of Page 1 of the Student Mental Stress Dashboard](screenshots/dashboard-page-01.png)

**What the page shows.** Page 1 focuses on who the students are and which coping methods they name. The top cards show **760 students**, **353 Male**, **336 Female**, **average age 23.92** and **average GPA 2.00**.

**KPI gauges.** Three gauges show average **Sleep Duration 8.09 hours**, **Family Support 2.97** and **Study Hours Per Week 29.13**. The gauge scales in the report run to about twice these values, so they are visual guides and not targets.

**Charts.**

- *Average of Mental Stress by Gender* shows **5.65** for Not Specified, **5.35** for Female and **5.32** for Male. The percentages on this chart are shares of the summed stress score, not shares of student count.
- *Relationship Stress vs Peer Pressure by Gender* compares two coded stress answers across gender groups. All values are close, around **2.95 to 3.07**.
- *Stress Coping Mechanisms* counts the main method named. **Reading (91)** and **Travelling (85)** are the most common. **Talking to Friends (60)** is the least common in this file.

**Slicers.** Gender, Student ID, Age and GPA can filter the page.

**What a reader can learn.** This page is a starting point. It shows the size of the groups and which coping labels are most common. The small gaps between gender averages do not prove that gender causes different stress.

### Page2 — Counseling, family history and habits by age

![Full screenshot of Page2 of the Student Mental Stress Dashboard](screenshots/dashboard-page-02.png)

**What the page shows.** Page2 adds support and background information. It repeats the main cards: **760 students**, **353 Male**, **336 Female**, **average age 23.92** and **average GPA 2.00**.

**KPI gauges.** Three gauges show average **Social Media 4.23 hours per day**, **Physical Exercise 4.93 hours per week** and **Relationship Stress 2.96**.

**Charts.**

- *Sum of Student by Counseling Attendance* shows **387 No (50.92%)** and **373 Yes (49.08%)**.
- *Sum of Student by Family Mental Health History* shows **384 Yes (50.53%)** and **376 No (49.47%)**.
- *Count of Student by Age* shows the age distribution. The largest bars are around the early twenties, with counts of about **70 to 72** in those age values.
- *Average of Social Media by gender* shows **3.10** for Female, **3.06** for Not Specified and **2.99** for Male.

**Slicers.** Student ID, Gender, Age and GPA can filter the page.

**What a reader can learn.** This page helps a decision-maker see that counseling attendance is almost evenly split and that social media averages are very close across gender groups. It supports questions, not final answers.

---

## 9. Key Insights

There are two kinds of numbers here:

- **Original Power BI dashboard results** — the cards and charts shown in the screenshots.
- **Additional Python analysis** — correlations and group tests calculated later from the original PBIX. These results are not visuals in the dashboard.

The grouped averages and counts are in [`data/student_mental_stress_aggregated.csv`](data/student_mental_stress_aggregated.csv). The Python results are in [`data/statistical_summary.csv`](data/statistical_summary.csv).

**From the original Power BI dashboard**

- Gender stress averages: Not Specified **5.65**, Female **5.35**, Male **5.32**.
- Coping counts: Reading **91**, Travelling **85**, Yoga **80**, Talking to Friends **60**.
- Counseling: **373** attended, **387** did not.
- Family mental health history: **384** Yes, **376** No.
- Average social media by gender: Female **3.10**, Not Specified **3.06**, Male **2.99**.

**Additional Python analysis**

1. **No strong single driver.** The strongest correlation with Mental Stress Level is Relationship Stress at **r = -0.086** (Spearman **-0.087**). Study Hours is **r = -0.081** and Sleep is **r = +0.068**. These are small links.

2. **Coping averages differ, but not clearly.** Yoga averages **5.90 / 10** (80 students) and Travelling **4.53 / 10** (85 students). The corrected test gives **p = 0.26**, so there is no clear difference between coping groups.

3. **Counseling shows a small gap.** Students who attended counseling average **5.22** (373 students). Students who did not average **5.50** (387 students). The test gives **p = 0.17**, so this gap is not statistically clear.

4. **Sleep bands show a pattern.** Students reporting **9-10 hours** average **5.83**, while **7-8 hours** average **5.10**. The bands were created for this analysis, not stored in the PBIX. The result is **p = 0.077**, above the corrected threshold.

5. **Gender groups are close.** The dashboard averages above are close. The Python group test gives **p = 0.69**, so there is no clear difference.

6. **Family history and medical condition show no clear signal.** Family history averages **5.36** for both Yes and No. Medical condition averages **5.45** for Yes and **5.29** for No. Results are **p = 0.99** and **p = 0.43**.

**What the findings may mean**

- Stress ratings in this file are similar across most groups.
- The coping averages may reflect who chooses each activity, not what the activity causes. A stressed student may be more likely to choose a certain coping method.
- The counseling gap may be useful as a question to study, not as proof that counseling works.

**Limits**

- I tested **11 groupings** with Welch t-tests or Kruskal-Wallis tests and used a Bonferroni-corrected threshold of **0.00455**. **None** of the 11 tests passed that threshold.
- These are one-time answers. They cannot show change over time.
- Correlation is not causation. No direction of cause can be claimed.
- The source does not document survey questions, collection method or consent.

---

## 10. Recommendations

These suggestions follow the data carefully. They are not cures.

**Responsible use.** This dashboard is for educational analysis only. It is not a medical diagnosis and it should not be used to assess or label any person's mental health. Do not use it for clinical decisions.

**For students**

- Treat a high personal stress rating as a reason to talk to someone you trust, not as a label.
- Notice your own sleep and study habits. This file shows group averages, not a personal rule.
- Try more than one coping option and keep what helps you.

**For the university**

- Keep counseling easy to find. In this file, attendees rate stress slightly lower, but the difference is not clear.
- Keep discussing workload and rest. The sleep-band pattern is interesting, but it does not prove a cause.
- Collect better data with clear consent before using it for decisions.

**For future analysis**

- Collect repeated measurements, not one answer per student.
- Add context such as exam periods and keep sensitive fields separate.
- Report corrected test thresholds beside the numbers.

---

## 11. What I Learned

This was my first Power BI project, made about one month after I started learning. I was still learning data preparation and data modeling.

I stored everything in **one sheet** and used helper columns instead of DAX measures. That produced a working report, but I later realised the model could be better.

I learned three simple ideas:

- A **flat table** is easy to begin with, but it repeats information.
- **Normalization** is a design choice that can reduce repeated data. It is not a rule forced by Power Query.
- A **star schema** can make analysis easier when the data grows.

Today I would remove the helper columns, add measures, and split labels into small related tables. I would also add an Insights page that shows the corrected test results in plain English. I did not do these things in the original file, and I do not claim that I did.

---

## 12. Tools & Technologies

- **Power BI Desktop** — report pages, visuals and slicers.
- **Power Query** — CSV load, type changes, gender label cleanup and helper columns.
- **DAX** — not used in the original file; no measures or calculated columns.
- **Python** — pandas, SciPy and PBIXRay to verify numbers and run tests. The results are published in [`data/statistical_summary.csv`](data/statistical_summary.csv).
- **Mermaid** — the simple model diagram in section 6.
- **GitHub** — project presentation and version control.

**Design style:** deep navy, muted blue and warm cream, following the Velvet Data Atelier — Blue Evolution style.

**Related files:** [privacy note](reports/privacy-and-publication-note.md) · [aggregated data](data/student_mental_stress_aggregated.csv) · [statistical summary](data/statistical_summary.csv) · [column dictionary](data/column_dictionary.csv) · [intro video](video/project-intro.mp4)
