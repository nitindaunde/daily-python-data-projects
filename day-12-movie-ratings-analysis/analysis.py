"""Day 12 - Movie Ratings Analysis (sample practice data).
Cleaning: remove 1 duplicate movie row, fill 1 missing Rating with median.
Then: top-rated, average rating by genre, by year, rating vs votes.
"""
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
df=pd.read_csv("movies_sample.csv")
print(f"Raw rows: {len(df)}")
df=df.drop_duplicates(subset=["Movie"],keep="first")
med=df["Rating"].median()
df["Rating"]=df["Rating"].fillna(med)
print(f"Clean movies: {len(df)}  (median Rating used for missing: {med})")
top=df.sort_values("Rating",ascending=False).head(5)
print("\nTop 5 rated:"); print(top[["Movie","Genre","Year","Rating","Votes"]].to_string(index=False))
by_genre=df.groupby("Genre")["Rating"].agg(["count","mean"]).round(2).sort_values("mean",ascending=False)
print("\nAverage rating by genre:"); print(by_genre.to_string())
by_year=df.groupby("Year")["Rating"].mean().round(2)
print("\nAverage rating by year:"); print(by_year.to_string())
print(f"\nOverall average rating: {df['Rating'].mean():.2f}")
print(f"Movies rated 8.0+: {(df['Rating']>=8.0).sum()} of {len(df)}")
most_voted=df.loc[df["Votes"].idxmax()]
print(f"Most voted: {most_voted['Movie']} ({most_voted['Genre']}, {int(most_voted['Year'])}) {int(most_voted['Votes']):,} votes, rating {most_voted['Rating']}")
plt.figure(figsize=(8,4.5)); top.sort_values("Rating").plot.barh(x="Movie",y="Rating",legend=False,color="#2563eb"); plt.title("Day 12 - Top 5 rated movies (sample data)"); plt.xlabel("Rating"); plt.xlim(0,10); plt.tight_layout(); plt.savefig("top_rated.png",dpi=150); plt.close()
plt.figure(figsize=(8,4.5)); by_genre["mean"].plot.bar(color="#16a34a"); plt.title("Day 12 - Average rating by genre (sample data)"); plt.ylabel("Average rating"); plt.ylim(0,10); plt.xticks(rotation=0); plt.tight_layout(); plt.savefig("rating_by_genre.png",dpi=150); plt.close()
print("\nCharts saved: top_rated.png, rating_by_genre.png")
