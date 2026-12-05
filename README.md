# Cyclistic Bike-Share Case Study (2025)

## Project overview

This case study analyses 2025 Cyclistic bike-share trip data to
understand how **annual members** and **casual riders** use the service
differently.

The business question is:

> **How do annual members and casual riders use Cyclistic bikes
> differently?**

The goal is to use observed riding patterns to suggest marketing
opportunities that could encourage casual riders to consider annual
memberships.

## Tools used

-   **Python** --- combining, cleaning and preparing the monthly data
-   **pandas** --- data manipulation and analysis support
-   **Google BigQuery / SQL** --- querying and summarising trip data
-   **Matplotlib** --- creating visualisations
-   **Visual Studio Code** --- writing and running Python scripts

## Dataset and preparation

The analysis uses 12 monthly CSV files covering January--December 2025.

  Preparation stage                                   Result
  ---------------------------------------------- -----------
  Rows in combined dataset                         5,552,994
  Invalid zero/negative-duration rides removed            29
  Rides longer than 24 hours removed                   5,585
  Rows in cleaned dataset                          5,547,380
  Duplicate ride IDs in final dataset                      0

The preparation process combined the monthly files, checked data
quality, removed the specified invalid-duration records, and created
analysis fields:

-   `ride_length_minutes`
-   `day_of_week`
-   `day_number`
-   `ride_month`
-   `ride_hour`

Short rides were retained. Missing station information was present in
the source data and was not treated as a reason to remove otherwise
usable rides.

## Analysis performed

Six SQL analyses were completed in BigQuery:

1.  Overall rider comparison
2.  Average and median ride duration
3.  Rides by day of the week
4.  Rides by month
5.  Rides by hour
6.  Bike type preference

The query results were exported to CSV and used to produce the six
charts in the `04 - Visualizations/Charts` folder.

## Key findings

### 1. Ride share

-   Annual members: **64.0%** of rides
-   Casual riders: **36.0%** of rides

Members account for the larger share of recorded trips.

### 2. Ride duration

  Rider category     Average duration   Median duration
  ---------------- ------------------ -----------------
  Member                 11.9 minutes       8.6 minutes
  Casual                 19.1 minutes      11.4 minutes

Casual rides are longer on both the average and median measures.

### 3. Day of the week

Member ride volume is strongest across weekdays, with Thursday the
highest day in the comparison. Casual ride volume is highest on
Saturday.

### 4. Month

Both rider categories reach their highest monthly ride volume in August.
Ride volume declines towards the end of the year.

### 5. Hour of the day

Members show pronounced morning and late-afternoon peaks, particularly
around 08:00 and 17:00. Casual activity is more gradual through the day
and also peaks around 17:00.

### 6. Bike type

  Bike type         Members   Casual riders
  --------------- --------- ---------------
  Classic bike        35.9%           33.5%
  Electric bike       64.1%           66.5%

Electric bikes account for the majority of rides in both groups.

## Business recommendations

1.  **Test weekend-focused membership campaigns.** Casual riding is
    highest on Saturdays, so Cyclistic could test membership messaging
    aimed at regular weekend riders.
2.  **Target frequent casual riders.** Longer average and median trip
    durations create an opportunity to explain membership options to
    casual riders who use the service repeatedly.
3.  **Plan campaigns ahead of high-demand periods.** Both groups have
    their highest monthly ride volume in August, suggesting a potential
    opportunity to test campaigns before the seasonal peak.
4.  **Highlight electric-bike availability.** Electric bikes make up the
    majority of rides in both rider categories.
5.  **Tailor messages to usage patterns.** Weekday-focused messaging may
    suit member usage patterns, while weekend-focused messaging may
    better reach casual riders.

These are recommendations to test, not proven outcomes. Current
membership prices and ride charges should be compared before making
savings claims.

## Limitations

-   The dataset records trips, not unique customers. One person may take
    multiple rides.
-   The data does not directly identify trip purpose, such as commuting
    or recreation.
-   Some station information is missing.
-   Weather, holidays and other external factors were not included in
    this analysis.
-   Ride duration alone cannot establish whether an individual would
    save money with an annual membership.
-   Descriptive patterns do not prove that a marketing campaign will
    increase membership conversions.

## Repository structure

``` text
Cyclistic Bike-Share Case Study/
│
├── Data/
│   └── Original monthly CSV files
│
├── 02 - Cleaned Data/
│   ├── cyclistic_combined_2025.csv
│   ├── cyclistic_cleaned_2025.csv
│   ├── cleaning_log_2025.txt
│   ├── data_quality_report.txt
│   └── BigQuery Upload/
│
├── 03 - SQL Analysis/
│   ├── 01_rider_comparison.sql
│   ├── 02_ride_duration.sql
│   ├── 03_weekday_analysis.sql
│   ├── 04_monthly_analysis.sql
│   ├── 05_hourly_analysis.sql
│   └── 06_bike_type_analysis.sql
│
├── 04 - Visualizations/
│   ├── Overall rider comparison.csv
│   ├── Average ride duration.csv
│   ├── Rides by day of the week.csv
│   ├── Rides by month.csv
│   ├── Rides by hour.csv
│   ├── Bike type preference.csv
│   └── Charts/
│       ├── 01_overall_rider_comparison.png
│       ├── 02_average_ride_duration.png
│       ├── 03_rides_by_weekday.png
│       ├── 04_rides_by_month.png
│       ├── 05_rides_by_hour.png
│       └── 06_bike_type_preference.png
│
├── 05 - Final Report/
│   └── Cyclistic_Bike_Share_Case_Study.docx
│
├── 06 - Portfolio/
│
├── cyclistic_cleaning.py
├── cyclistic_quality_check.py
├── cyclistic_cleaning_final.py
├── split_for_bigquery.py
├── create_charts.py
└── README.md
```

*The structure above documents the project organisation. Keep large raw
and cleaned CSV files outside the public GitHub repository unless you
have checked file size and redistribution permissions.*

## Conclusion

The 2025 data shows differences in ride duration and usage timing
between annual members and casual riders. Members generate the larger
share of trips and show stronger weekday and commuting-hour patterns.
Casual riders take longer trips on average and have their highest weekly
activity on Saturdays. Both groups predominantly use electric bikes.

These findings give Cyclistic a basis for testing more targeted
membership marketing. Campaign performance should ultimately be
evaluated using membership sign-ups, conversion rates and financial
results.

------------------------------------------------------------------------

**Project type:** Data analytics case study\
**Analysis period:** January--December 2025\
**Status:** Data preparation, SQL analysis, visualisation and written
recommendations completed.
