import sqlite3
import pandas as pd

conn = sqlite3.connect("output/movie_analytics.db")

movie_ratings = pd.read_csv("output/movie_ratings_joined.csv")
movie_summary = pd.read_csv("output/movie_summary.csv")
user_summary = pd.read_csv("output/user_summary.csv")
genre_summary = pd.read_csv("output/genre_summary.csv")

movie_ratings.to_sql("movie_ratings", conn, if_exists="replace", index=False)
movie_summary.to_sql("movie_summary", conn, if_exists="replace", index=False)
user_summary.to_sql("user_summary", conn, if_exists="replace", index=False)
genre_summary.to_sql("genre_summary", conn, if_exists="replace", index=False)

conn.close()

print("All data loaded into SQLite.")