import pandas as pd
import ast
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# LOAD DATA
movies = pd.read_csv(
    os.path.join(BASE_DIR, "data", "tmdb_5000_movies.csv")
)
credits = pd.read_csv(
    os.path.join(BASE_DIR, "data", "tmdb_5000_credits.csv")
)
movies = movies.merge(
    credits,
    left_on="id",
    right_on="movie_id"
)


# KEEP REQUIRED COLUMNS
movies = movies[
    [
        "movie_id",
        "title_x",
        "overview",
        "genres",
        "keywords",
        "cast",
        "crew",
        "vote_average",
        "release_date"
    ]
]


movies.rename(
    columns={"title_x":"title"},
    inplace=True
)


# REMOVE NULLS
movies.dropna(inplace=True)


# GENRE / KEYWORD FUNCTION
def extract_names(text):
    data = ast.literal_eval(text)
    return [item["name"] for item in data]


movies["genres"] = movies["genres"].apply(extract_names)

movies["keywords"] = movies["keywords"].apply(extract_names)



# CAST FUNCTION
def extract_cast(text):

    cast_list = []

    for item in ast.literal_eval(text):
        if len(cast_list) < 3:
            cast_list.append(item["name"])
        else:
            break

    return cast_list


movies["cast"] = movies["cast"].apply(extract_cast)



# DIRECTOR FUNCTION
def extract_director(text):

    for item in ast.literal_eval(text):
        if item["job"] == "Director":
            return item["name"]

    return ""


movies["director"] = movies["crew"].apply(extract_director)



# CREATE TAGS  <<< THIS WAS MISSING

movies["tags"] = (
    movies["overview"] + " " +
    movies["genres"].apply(lambda x:" ".join(x)) + " " +
    movies["keywords"].apply(lambda x:" ".join(x)) + " " +
    movies["cast"].apply(lambda x:" ".join(x)) + " " +
    movies["director"]
)


movies["tags"] = movies["tags"].str.lower()



# VECTORIZE

cv = CountVectorizer(
    max_features=5000,
    stop_words="english"
)


vectors = cv.fit_transform(
    movies["tags"]
).toarray()


similarity = cosine_similarity(vectors)


print(vectors.shape)
print(similarity.shape)
similarity = cosine_similarity(vectors)


def recommend(movie):

    index = movies[movies["title"] == movie].index[0]

    distances = similarity[index]

    movies_list = sorted(
        list(enumerate(distances)),
        reverse=True,
        key=lambda x:x[1]
    )

    for i in movies_list[1:6]:
        print(movies.iloc[i[0]]["title"])


recommend("Avatar")

import pickle


pickle.dump(
    movies,
open(os.path.join(BASE_DIR,"models","movies.pkl"),"wb")
)


pickle.dump(
    similarity,
open(os.path.join(BASE_DIR, "models", "similarity.pkl"), "wb")
)
print("saved successfully")




