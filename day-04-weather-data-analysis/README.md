# Day 4 — Weather Data Analysis

**20-day Python + Data Analyst plan — Day 4 of 20**

## What I did

I analysed daily weather data (`weather.csv`, 31 rows: Date, City, Temperature, Humidity, Rainfall, Condition — Sep to Nov 2026, Aurangabad sample data) with Python and Pandas — the same cleaning habit as Days 1–3, on time-series data.

Steps:
1. Loaded the CSV with Pandas, parsing dates.
2. Found 1 missing Temperature (30 Oct) and filled it with the median temperature, 30.3 °C — so no day is lost.
3. Removed 1 duplicate row (5 Sep, entered twice).
4. Grouped by month and calculated **average temperature by month**, hottest/coldest month and day, average humidity and total rainfall.
5. Made 2 charts with Matplotlib and saved them as PNGs.

## Results

| Finding | Value |
|---|---|
| Days after cleaning | 30 (Sep–Nov 2026) |
| Average temperature — Sep 2026 | 32.0 °C |
| Average temperature — Oct 2026 | 30.2 °C |
| Average temperature — Nov 2026 | 27.7 °C |
| Temperature fall, Sep → Nov | 4.3 °C |
| Hottest day | 21 Sep 2026 — 33.4 °C |
| Coldest day | 27 Nov 2026 — 26.5 °C |
| Overall average temperature | 30.0 °C |
| Average humidity | 55.8% |
| Total rainfall (Sep–Nov) | 15.4 mm (Sep 14.2 · Oct 1.2 · Nov 0.0) |
| Rainy days | 5 out of 30 |
| Days by condition | Sunny 18 · Cloudy 9 · Light Rain 3 |

## Skills used

- Python, Pandas — `read_csv` with `parse_dates`, `isnull`, `fillna`, `drop_duplicates`, `groupby`, `mean`, `idxmax` / `idxmin`
- Data cleaning — handling missing values, removing duplicates
- Time-series basics — extracting month from dates, grouping by month
- Matplotlib — line chart, bar chart, saving charts as PNG

## Files

- `weather.csv` — the raw weather data (31 rows)
- `analysis.py` — the full cleaning + analysis script (run it with `python3 analysis.py`)
- `daily_temperature.png` — chart: daily temperature line chart, Sep–Nov
- `avg_temp_by_month.png` — chart: average temperature by month

## How to run

```bash
pip install pandas matplotlib
python3 analysis.py
```

## What I learned

Grouping by month turns 30 daily readings into a clear story: temperature fell 4.3 °C from September to November, September had almost all the rain (14.2 of 15.4 mm), and November was completely dry. The same cleaning steps from Days 1–3 worked again on time-series data.
