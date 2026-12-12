# Day 12 — Movie Ratings Analysis

Part of my 20-day Python + Data Analyst plan — one small project every day.

## Question
Which genre rates highest, which movies top the list, and does a high
rating also mean the most votes?

## Data
`movies_sample.csv` — sample data created for practice (not real movie
ratings; movies are labelled Movie A–T):
21 raw rows = 20 movies across Drama, Comedy, Action, Thriller and
Romance (2018–2024), plus 1 duplicate row and 1 missing Rating value.

## Cleaning
- Removed 1 duplicate movie row
- Filled 1 missing Rating with the median, 8.0 (same rule as earlier days)
- Clean data: 20 movies

## Findings
- Top rated: Movie A (Drama, 2021) 8.8; then Movie M (Thriller, 2022) 8.7
  and Movie B (Drama, 2023) 8.6
- Average rating by genre: Drama 8.43 highest, Thriller 8.10,
  Action 7.98, Comedy and Romance 7.88 each
- Overall average rating 8.05; 12 of 20 movies rated 8.0 or above
- Most voted is not top rated: Movie I (Action, 2023) has 150,000 votes
  at 8.5 — popularity and rating are different things
- Best average year in this sample: 2022 at 8.45

## Files
- `analysis.py` — cleaning + analysis + charts
- `movies_sample.csv` — sample data
- `top_rated.png`, `rating_by_genre.png` — charts

Run: `python3 analysis.py` (needs pandas + matplotlib)

Tomorrow: Day 13 — Sales Dashboard in Excel.
