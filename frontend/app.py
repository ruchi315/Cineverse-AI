import streamlit as st
import requests
import pickle
import os
import ast

# ---------------- PATH ----------------

BASE_DIR = os.path.dirname(
    os.path.dirname(
        os.path.abspath(__file__)
    )
)

movies = pickle.load(
    open(
        os.path.join(BASE_DIR, "models/movies.pkl"),
        "rb"
    )
)

# ---------------- PAGE ----------------

st.set_page_config(
    page_title="Cineverse AI",
    page_icon="🎬",
    layout="wide"
)

st.title("🎬 Cineverse AI")
st.write("AI Movie Recommendation System")

# ---------------- HELPERS ----------------

def extract_names(column):
    values = []

    for item in column.dropna():

        try:

            if isinstance(item, list):
                data = item

            elif isinstance(item, str):
                data = ast.literal_eval(item)

            else:
                continue

            for obj in data:

                if isinstance(obj,dict):
                    if "name" in obj:
                        values.append(obj["name"])

                elif isinstance(obj,str):
                    values.append(obj.strip())

        except:
            continue

    return sorted(list(set(values)))

# ---------------- SIDEBAR ----------------

st.sidebar.header("Recommendation Filter")

option = st.sidebar.selectbox(
    "Recommend based on",
    [
        "Movie",
        "Genre",
        "Director"
    ]
)

# ---------------- FILTER OPTIONS ----------------

if option == "Movie":

    choice = st.sidebar.selectbox(
        "Select Movie",
        movies["title"].dropna().tolist()
    )

elif option == "Genre":

    genre_list = extract_names(
        movies["genres"]
    )

    choice = st.sidebar.selectbox(
        "Select Genre",
        genre_list
    )

elif option == "Director":

    director_list = extract_names(
        movies["crew"]
    )

    choice = st.sidebar.selectbox(
        "Select Director",
        director_list
    )

count = st.sidebar.slider(
    "Number of Recommendations",
    1,
    10,
    5
)

# ---------------- RECOMMEND ----------------

if st.button("🍿 Recommend"):

    params = {
        "count": count
    }

    if option == "Movie":
        params["movie"] = choice

    elif option == "Genre":
        params["genre"] = choice

    elif option == "Director":
        params["director"] = choice

    try:

        response = requests.get(
            "http://127.0.0.1:8000/recommend",
            params=params
        )

        if response.status_code == 200:

            data = response.json()

            if len(data) == 0:
                st.warning("No recommendations found.")

            else:

                st.subheader("Recommended Movies")

                for item in data:

                    with st.container():

                        st.subheader(item["title"])

                        col1, col2 = st.columns(2)

                        with col1:

                            st.write("⭐ Rating:", item["rating"])
                            st.write("📅 Year:", item["year"])
                            st.write("🎭 Genre:", item["genres"])

                        with col2:

                            st.write(item["overview"])

                        st.divider()

        else:

            st.error("FastAPI error")

    except:

        st.error("Cannot connect to FastAPI. Start uvicorn first.")