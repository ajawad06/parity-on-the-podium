# Parity on the Podium

**Education, gender and Olympic success: three interactive Tableau dashboards on the Games from 1992 to 2026.**

Do better-educated countries send more athletes and win more medals, and is the story different for women and men? "Parity" is equal participation, 50% women and 50% men. The "podium" is Olympic success. The project asks how close women have come to parity in taking part and in winning, and how a country's schooling fits in. It uses Olympic athlete records, national schooling data and population data, shown in 12 visualizations.

Course project for CS 366 Data Visualization, Fall 2026, NUST SEECS (BSCS-D). Instructor: Dr. Arham Muslim.

**Authors:** Abdullah Jawad, Muhammad Fasih ul Islam, Muhammad Hassaan Nadeem (group FAH).

## Key findings

- Women's share of athletes rose from under 30% in 1992 to nearly 50%, and it rose in every girls' schooling band.
- More schooling goes with more medals per athlete, but loosely. The typical country improves from Low to High schooling, then flattens at Very high (median about 0.052 at High, about 0.045 at Very high).
- Women have a higher medal rate than men in 3 of 4 schooling bands, with the widest gap in the Very high band.
- Across 192 countries, a country's average girls' schooling does not predict women's share of its team (R-squared 0.0004, p = 0.79).
- These are associations, not causes. Schooling is a country-level average and the data has no GDP or funding variables.

## Dashboards

| Dashboard | Question | Charts |
|---|---|---|
| 1. Women's participation | Who takes part? | Line chart, butterfly chart, dumbbell plot, choropleth map |
| 2. Education and medals | Who wins? | Bubble scatter, box plot, heatmap, treemap |
| 3. Girls' schooling and the gender gap | How does girls' schooling change both? | Slope chart, lollipop chart, stacked area, dumbbell plot |

Interactions: a Season control (Dashboard 1), Season and Year filters (Dashboards 2 and 3), a brush-to-filter action on Dashboard 2, a highlight action on Dashboard 3, and tooltips on every chart.

Colours: women red, men blue, Summer teal, Winter purple, education bands in sequential green.

Open `tableau/02-olympic-education-dashboards.twbx` in Tableau Desktop (built with 2026.2). `tableau/01-eda-exploration.twbx` holds the earlier exploratory analysis (11 charts).

## Data

| Source | What it gives |
|---|---|
| [olympicAthletes R package](https://github.com/moderndive/olympicAthletes), based on [Olympedia](https://www.olympedia.org/) | One row per athlete per event, 1896 to 2026 (315,094 rows) |
| [UNDP Human Development Report 2026, processed by Our World in Data](https://ourworldindata.org/grapher/years-of-schooling) | Average years of schooling of adults 25 and over, for girls, boys and both sexes, 1990 to 2025 |
| [Our World in Data, Population](https://ourworldindata.org/grapher/population) | Population by country and year |

Check each source's licence before reusing the data.

Integrated output: `olympics_education_master.csv` (162,287 rows, 30 columns, Games 1992 to 2026) and `country_year_summary.csv` (one row per country per Games).

## Rebuild the data

Requires Python 3 with `pandas` and `pyreadr`.

```bash
pip install pandas pyreadr
python scripts/build_master.py data/raw data/processed
```

The script prints a log line for every step and writes `cleaning_log.txt`. Main steps: keep Games from 1992, clean age, drop duplicates and rows with no country code, blank impossible height and weight, count one medal per country, Games, event and medal type, map country codes to ISO3, then left join schooling and population on ISO3 and year. Missing values are left empty, not filled.

## Folder map

```
data/raw/         original downloads, never edited
data/processed/   master table, country-by-year summary, cleaning log
scripts/          build_master.py
tableau/          the two Tableau workbooks
reports/          project reports
slides/           presentations
docs/             project decisions log
```

## Limitations

- Association, not cause. No GDP, funding or athlete-population data.
- Medal data is incomplete from 2018 in the source. The athlete-level charts (heatmap and the medal-rate dumbbell) do not use the medal-complete filter.
- Countries move between schooling bands over time, which affects the stacked area chart.
- Small countries can show extreme shares and rates.

## Future work

Add GDP and sports spending, apply the medal-complete filter everywhere, add a map drill-down to a country's sports, and test the dashboards with other students.
