import pandas as pd

# Load datasets
movies = pd.read_csv("../data/tmdb_5000_movies.csv")
credits = pd.read_csv("../data/tmdb_5000_credits.csv")

# Basic Information
print("=" * 50)
print("MOVIES DATASET")
print("=" * 50)
print(movies.head())

print("\nShape:", movies.shape)

print("\nColumns:")
print(movies.columns.tolist())

print("\n")

print("=" * 50)
print("CREDITS DATASET")
print("=" * 50)
print(credits.head())

print("\nShape:", credits.shape)

print("\nColumns:")
print(credits.columns.tolist())