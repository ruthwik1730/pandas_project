
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("movie_ratings.csv")

print("Dataset Loaded Successfully!\n")
print(df.head())

print("\n--- Dataset Info ---")
print(df.info())

print("\n--- Summary Statistics ---")
print(df.describe())

top_movies = df.sort_values(by="rating", ascending=False)
print("\n--- Top Movies by Rating ---")
print(top_movies)

genre = "Action"
filtered = df[df["genre"] == genre]
print(f"\n--- Movies in Genre: {genre} ---")
print(filtered)

avg_rating = df.groupby("genre")["rating"].mean().reset_index()
print("\n--- Average Rating by Genre ---")
print(avg_rating)

idx = df.groupby("genre")["rating"].idxmax()
best_per_genre = df.loc[idx]
print("\n--- Highest Rated Movie in Each Genre ---")
print(best_per_genre)

year_filter = 2015
recent_movies = df[df["year"] >= year_filter]
print(f"\n--- Movies Released After {year_filter} ---")
print(recent_movies)

plt.figure(figsize=(8, 5))
plt.hist(df["rating"], bins=5)
plt.xlabel("Ratings")
plt.ylabel("Number of Movies")
plt.title("Movie Rating Distribution")
plt.show()

plt.figure(figsize=(8, 5))
plt.bar(avg_rating["genre"], avg_rating["rating"])
plt.xlabel("Genre")
plt.ylabel("Average Rating")
plt.title("Average Rating by Genre")
plt.show()
