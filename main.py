from fastapi import FastAPI
from recommender import recommend

app = FastAPI()


@app.get("/")
def home():

    return {
        "message": "Cineverse AI API running"
    }


@app.get("/recommend")
def recommendation(
    movie: str = None,
    genre: str = None,
    director: str = None,
    count: int = 5
):

    return recommend(
        movie=movie,
        genre=genre,
        director=director,
        count=count
    )