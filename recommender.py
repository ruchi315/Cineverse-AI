import pickle
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

movies = pickle.load(
    open(
        os.path.join(BASE_DIR, "models/movies.pkl"),
        "rb"
    )
)

similarity = pickle.load(
    open(
        os.path.join(BASE_DIR, "models/similarity.pkl"),
        "rb"
    )
)


def recommend(movie=None, genre=None, director=None, count=5):

    # ---------------- Movie Recommendation ----------------

    if movie:

        index = movies[
            movies["title"] == movie
        ].index[0]

        distances = similarity[index]

        movie_list = sorted(
            enumerate(distances),
            key=lambda x: x[1],
            reverse=True
        )[1:count + 1]

        result = []

        for i, _ in movie_list:

            row = movies.iloc[i]

            result.append(
                format_movie(row)
            )

        return result

    # ---------------- Genre / Director Filter ----------------

    filtered = movies.copy()

    if genre:

        filtered = filtered[
            filtered["genres"]
            .astype(str)
            .str.contains(
                genre,
                case=False,
                na=False
            )
        ]

    if director:

        filtered = filtered[
            filtered["crew"]
            .astype(str)
            .str.contains(
                director,
                case=False,
                na=False
            )
        ]

    return [
        format_movie(row)
        for _, row in filtered.head(count).iterrows()
    ]


def format_movie(row):

    return {

        "title": row["title"],

        "rating": float(
            row["vote_average"]
        ),

        "year": str(
            row["release_date"]
        )[:4],

        "genres": str(
            row["genres"]
        ),

        "overview": str(
            row["overview"]
        )
    }