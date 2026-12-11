# Day 11 — IPL / Cricket Data Analysis

Part of my 20-day Python + Data Analyst plan — one small project every day.

## Question
Who scores the most runs, who scores fastest, and which team totals highest?

## Data
`batting_sample.csv` — sample data created for practice (not real IPL
season stats; players are labelled Player A–T):
21 raw rows = 20 players across CSK, MI, RCB, KKR, SRH, RR and DC,
plus 1 duplicate row and 1 missing Runs value.

## Cleaning
- Removed 1 duplicate player row
- Filled 1 missing Runs with the median, 440 (same rule as Days 1, 5, 9, 10)
- Clean data: 20 players

## Findings
- Top scorer: Player G (RCB), 660 runs; then Player M (SRH) 640 and
  Player A (CSK) 620
- Best strike rate: Player M (SRH), 152.4 — second-most runs and fastest
- Runs by team (sample players only): SRH 1,435, RCB 1,420, CSK 1,415,
  MI 1,310, KKR 1,280, RR 1,210, DC 790 (DC has only 2 sample players)
- Total runs 8,860; average 443 runs per player
- 59.2% of all runs came from boundaries (fours and sixes)

## Files
- `analysis.py` — cleaning + analysis + charts
- `batting_sample.csv` — sample data
- `top_scorers.png`, `runs_by_team.png` — charts

Run: `python3 analysis.py` (needs pandas + matplotlib)

Tomorrow: Day 12 — Movie Ratings Analysis.
