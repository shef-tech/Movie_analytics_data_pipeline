import zipfile
import os
import pandas as pd

zip_path = "ml-latest-small.zip"
extract_path = "data"

os.makedirs(extract_path, exist_ok=True)

with zipfile.ZipFile(zip_path, "r") as zip_ref:
    zip_ref.extractall(extract_path)

movies = pd.read_csv("data/ml-latest-small/movies.csv")
ratings = pd.read_csv("data/ml-latest-small/ratings.csv")

print("Dataset extracted and loaded.")
print("Movies shape:", movies.shape)
print("Ratings shape:", ratings.shape)