import os
import pandas as pd

movies = pd.read_csv("data/ml-latest-small/movies.csv")
ratings = pd.read_csv("data/ml-latest-small/ratings.csv")

movie_ratings = ratings.merge(movies, on="movieId", how="left")

movie_summary = (
    movie_ratings.groupby(["movieId", "title", "genres"])
    .agg(
        avg_rating=("rating", "mean"),
        rating_count=("rating", "count")
    )
    .reset_index()
)

movie_summary = movie_summary[movie_summary["rating_count"] >= 20]
movie_summary = movie_summary.sort_values(
    by=["avg_rating", "rating_count"],
    ascending=[False, False]
)

user_summary = (
    movie_ratings.groupby("userId")
    .agg(
        total_ratings=("rating", "count"),
        avg_user_rating=("rating", "mean")
    )
    .reset_index()
    .sort_values(by="total_ratings", ascending=False)
)

genre_data = movie_ratings.copy()
genre_data["genres"] = genre_data["genres"].str.split("|")
genre_data = genre_data.explode("genres")

genre_summary = (
    genre_data.groupby("genres")
    .agg(
        avg_genre_rating=("rating", "mean"),
        total_ratings=("rating", "count"),
        unique_movies=("movieId", "nunique"),
        unique_users=("userId", "nunique")
    )
    .reset_index()
    .sort_values(by="total_ratings", ascending=False)
)

os.makedirs("output", exist_ok=True)

movie_ratings.to_csv("output/movie_ratings_joined.csv", index=False)
movie_summary.to_csv("output/movie_summary.csv", index=False)
user_summary.to_csv("output/user_summary.csv", index=False)
genre_summary.to_csv("output/genre_summary.csv", index=False)

print("Transformation complete.")