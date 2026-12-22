
import random

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

movies = [
    {
        "id": 1,
        "title": "Inception",
        "director": "Christopher Nolan",
        "year": 2010,
        "rating": 8.8,
        "genres": ["sci-fi", "thriller"],
        "watched": True,
    },
    {
        "id": 2,
        "title": "Interstellar",
        "director": "Christopher Nolan",
        "year": 2014,
        "rating": 8.7,
        "genres": ["sci-fi", "drama"],
        "watched": True,
    },
    {
        "id": 3,
        "title": "The Dark Knight",
        "director": "Christopher Nolan",
        "year": 2008,
        "rating": 9.0,
        "genres": ["action", "crime"],
        "watched": False,
    },
    {
        "id": 4,
        "title": "Parasite",
        "director": "Bong Joon-ho",
        "year": 2019,
        "rating": 8.5,
        "genres": ["thriller", "drama"],
        "watched": False,
    },
]


class Movie(BaseModel):
    title: str
    director: str
    year: int
    rating: float = Field(ge=0, le=10)
    genres: list[str] = Field(default_factory=list)
    watched: bool = False


class MovieUpdate(BaseModel):
    title: str | None = None
    director: str | None = None
    year: int | None = None
    rating: float | None = Field(default=None, ge=0, le=10)
    genres: list[str] | None = None
    watched: bool | None = None


@app.get("/")
def root():
    return {"message": "Movie Notebook API is running"}


@app.get("/movies")
def get_movies(genre: str | None = None, q: str | None = None):
    result = []

    for movie in movies:
        if genre and genre not in movie["genres"]:
            continue

        if q and q.lower() not in movie["title"].lower():
            continue

        result.append(movie)

    return result


@app.get("/movies/random")
def random_movie():
    if len(movies) == 0:
        raise HTTPException(status_code=404, detail="No movies yet")

    return random.choice(movies)


@app.get("/movies/{movie_id}")
def get_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            return movie

    raise HTTPException(status_code=404, detail="Movie not found")


@app.post("/movies", status_code=201)
def add_movie(movie: Movie):
    for existing in movies:
        if existing["title"].lower() == movie.title.lower():
            raise HTTPException(
                status_code=409,
                detail="Movie already exists"
            )

    new_id = 1

    for existing in movies:
        if existing["id"] >= new_id:
            new_id = existing["id"] + 1

    new_movie = {"id": new_id}
    new_movie.update(movie.model_dump())

    movies.append(new_movie)

    return new_movie


@app.patch("/movies/{movie_id}")
def update_movie(movie_id: int, changes: MovieUpdate):
    for movie in movies:
        if movie["id"] == movie_id:
            movie.update(changes.model_dump(exclude_unset=True))
            return movie

    raise HTTPException(status_code=404, detail="Movie not found")


@app.delete("/movies/{movie_id}", status_code=204)
def delete_movie(movie_id: int):
    for movie in movies:
        if movie["id"] == movie_id:
            movies.remove(movie)
            return

    raise HTTPException(status_code=404, detail="Movie not found")


@app.get("/stats")
def get_stats():
    watched = 0
    by_genre = {}

    for movie in movies:
        if movie["watched"]:
            watched += 1

        for genre in movie["genres"]:
            by_genre[genre] = by_genre.get(genre, 0) + 1

    return {
        "total": len(movies),
        "watched": watched,
        "by_genre": by_genre
    }
