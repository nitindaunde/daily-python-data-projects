"""Day 11 - IPL / Cricket Data Analysis (sample practice data).

Cleaning: remove 1 duplicate player row, fill 1 missing Runs with the median.
Then: top scorers, strike rate, runs by team, boundary runs share.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

df = pd.read_csv("batting_sample.csv")
print(f"Raw rows: {len(df)}")

df = df.drop_duplicates(subset=["Player"], keep="first")
median_runs = df["Runs"].median()
df["Runs"] = df["Runs"].fillna(median_runs)
print(f"Clean players: {len(df)}  (median Runs used for missing: {median_runs:.0f})")

df["StrikeRate"] = (df["Runs"] / df["Balls"] * 100).round(1)
df["BoundaryRuns"] = df["Fours"] * 4 + df["Sixes"] * 6
df["BoundaryPct"] = (df["BoundaryRuns"] / df["Runs"] * 100).round(1)

top = df.sort_values("Runs", ascending=False).head(5)
print("\nTop 5 run scorers:")
print(top[["Player", "Team", "Runs", "Balls", "StrikeRate"]].to_string(index=False))

best_sr = df.loc[df["StrikeRate"].idxmax()]
print(f"\nBest strike rate: {best_sr['Player']} ({best_sr['Team']}) "
      f"{best_sr['StrikeRate']} with {best_sr['Runs']:.0f} runs")

by_team = df.groupby("Team")["Runs"].sum().sort_values(ascending=False)
print("\nTotal runs by team (sample players only):")
print(by_team.to_string())

print(f"\nTotal runs (all sample players): {df['Runs'].sum():.0f}")
print(f"Average runs per player: {df['Runs'].mean():.1f}")
print(f"Boundary runs share overall: "
      f"{df['BoundaryRuns'].sum() / df['Runs'].sum() * 100:.1f}%")

plt.figure(figsize=(8, 4.5))
top.sort_values("Runs").plot.barh(x="Player", y="Runs", legend=False, color="#2563eb")
plt.title("Day 11 - Top 5 run scorers (sample data)")
plt.xlabel("Runs"); plt.tight_layout()
plt.savefig("top_scorers.png", dpi=150); plt.close()

plt.figure(figsize=(8, 4.5))
by_team.plot.bar(color="#16a34a")
plt.title("Day 11 - Runs by team, sample players only")
plt.ylabel("Runs"); plt.xticks(rotation=0); plt.tight_layout()
plt.savefig("runs_by_team.png", dpi=150); plt.close()
print("\nCharts saved: top_scorers.png, runs_by_team.png")
