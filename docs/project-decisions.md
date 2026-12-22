CS 366 DATA VISUALIZATION: PROJECT DECISIONS LOG
Assignment 2 (EDA) and Project Task 2 (dataset and EDA slides)
Both due 13 Dec 2026, 23:59 on LMS. Final project due 22 Dec 2026, 09:00.

1. DOMAIN
Education, gender and Olympic sport.
Core question: how does a country's education level relate to its Olympic participation and success, and how does this differ for women and men.
Gender is kept as a normal column. The women's education vs women in sport analysis is a sub-analysis.

2. DATASETS
Main dataset: Olympic athletes, 1896-2026 (olympicAthletes R package, file olympic_athletes.rda).
  Link: https://github.com/moderndive/olympicAthletes
  Original source: Olympedia (https://www.olympedia.org/). 1896-2016 from an older scrape, 2018-2026 from Olympedia. Cite both.
  Size: 315,094 rows, 16 columns. One row per athlete per event.
Join dataset 1: average years of schooling, 1990-2025, for girls, boys and both genders.
  Source: UNDP Human Development Report (2026), with minor processing by Our World in Data.
  Link: https://ourworldindata.org/grapher/years-of-schooling
  Files: schooling-both.csv (7,219 rows), schooling-girls.csv (7,165 rows), schooling-boys.csv (7,165 rows).
Join dataset 2: population by country and year (Our World in Data), file population.csv.
Datasets we rejected: flights, airports and COVID (already used in labs), space data (too niche to defend), university rankings (replaced by the Olympic idea).

3. TOOLS
Cleaning and joining: Python script scripts/build_master.py (pandas and pyreadr).
EDA and dashboards: Tableau. The instructor said Tableau or Power BI is not mandatory.
Report: IEEE VGTC template (same one for Assignment 2 and the final project report).
Slides: PowerPoint for Task 2.

4. FOLDER STRUCTURE
olympic-education-dashboards/
  data/raw/         original downloads, never edited
  data/processed/   olympics_education_master.csv, country_year_summary.csv, cleaning_log.txt
  scripts/          build_master.py
  tableau/          01-eda-exploration.twbx, 02-olympic-education-dashboards.twbx
  reports/          project reports
  slides/           presentations
  docs/             this decisions log

Rebuild the data: python scripts/build_master.py data/raw data/processed

5. CLEANING AND JOIN DECISIONS
- Use Games from 1992 onward, because schooling data starts in 1990.
- Convert age from text to a number. Remove impossible ages (outside 10-80).
- Drop rows with no country code.
- Map Olympic country codes (NOC) to ISO3 codes, then join on country and year.
- Left join, so all Olympic rows are kept. Unmatched rows keep empty schooling and population values and are left out of charts that use those fields.
- Games in 2026 use 2025 values, because schooling data ends in 2025.
- Medal field: blank becomes "None". Add medal_won (1 or 0).
- Team medals are counted once per athlete. Decide how to handle this in charts (for example, count distinct country-event medals) and state it in the report.
- Count athletes with a distinct count on id, not row count.

6. RESULT OF THE JOIN (run on 13 Dec 2026)
- Master file: 162,287 rows and 27 columns. Meets the 5,000 rows and 8-10+ attributes rule.
- Schooling unmatched: 3,678 rows (2.3%).
- Population unmatched: 387 rows (0.2%).
- Country-year summary: 2,591 rows (one row per country and Games).
- Unmatched reasons: territories without UNDP data (Taiwan, North Korea, Puerto Rico, US and British Virgin Islands, Guam, Bermuda, Cayman), special teams (IOA, AIN, EOR), Yugoslavia (no longer exists), and 1990s gaps for Angola, Belarus and Uzbekistan (1992 to 1998 only).
- Girls and boys files have 7,165 rows and the Both file has 7,219, so schooling_gap is empty for a few country-years.

7. DERIVED FIELDS
Master file: medal_won, age_group, education_band, schooling_gap (boys minus girls), is_female, join_year.
Country-year summary: athletes, female_athletes, female_share, medals, athletes_per_million, medals_per_million.
Not included: team vs individual sport (can be added in Tableau as a calculated field).

8. DRAFT OBJECTIVES (refine after EDA)
1. Does national schooling relate to Olympic participation and medals per million people?
2. How has women's participation changed since 1992?
3. Is girls' schooling linked to the female share of national delegations?
4. How do athlete profiles (age, height, weight, sport) differ by education band?
Likely stakeholders: IOC and national Olympic committee gender-equality officers, UNESCO and UN Women analysts, sports ministries, education researchers.

9. EDA SPLIT FOR THREE MEMBERS
Abdullah: data preparation, distributions and relationships (age, height, weight, schooling; schooling against medals per million).
Member 2: category comparisons and time (athletes and female share by Games, sport and sex, summer against winter).
Member 3: geography and the women's sub-analysis (world map of athletes per million, girls' schooling against female delegation share, countries that break the pattern).
Each member builds 3-4 charts and writes one sentence under each saying what it shows. Those sentences become the findings. Need at least 5 findings, aim for 6-8.

10. LIMITATIONS TO WRITE UP
- Schooling is a national average for adults aged 25 and over, not athlete education.
- Association is not causation. Wealth probably drives both education and medals. Add GDP as a control if there is time.
- Populous and rich countries have an advantage, so use per-million measures.
- Two source systems for Olympic data (older scrape and Olympedia) may differ in coding.
- Height and weight are about 26-28% missing in the Olympic data.
- Team medals are counted per athlete.

11. TIMELINE FOR 13 DEC
13:00-14:00 build master file (done)
14:00-17:30 everyone builds EDA charts and notes findings
17:30-18:30 pick best 6-8 findings and the 3-5 objectives
18:30-20:30 write the Assignment 2 report (VGTC template), build the Task 2 slides
20:30-22:00 cross-check every number and chart
22:00-22:30 submit the report with Tableau file, and the slides (one member submits each)

12. TASK 2 SLIDE OUTLINE
1. Title and group name
2. Why this domain and question
3. Datasets: source, size, attribute types
4. Cleaning and join steps with row counts
5. Data abstraction table (attribute types and ordering direction)
6. Dataset complexity
7-9. EDA highlights (screenshots)
10. Key findings (5 or more)
11. Objectives (3-5) and stakeholders
12. Who did what

13. REFERENCES TO INCLUDE
- olympicAthletes R package (https://github.com/moderndive/olympicAthletes, https://cran.r-project.org/web/packages/olympicAthletes/index.html)
- Olympedia (https://www.olympedia.org/)
- UNDP Human Development Report (2026), via Our World in Data (years of schooling)
- Our World in Data population series
- Check license and citation terms on each page before submitting.

14. WRITING RULES
- No em dashes anywhere (documents, slides, code comments).
- No mention of AI use in any deliverable or file metadata.
- Document author metadata: Abdullah Jawad.
- Every assignment document has these two lines at the end of page 1, bold, yellow highlight, centred:
  Name: Abdullah Jawad
  Qalam ID: 502038