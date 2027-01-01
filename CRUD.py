from movie_db import get_connection
from fastapi import HTTPException, APIRouter
from schemas import PostMovie, MovieResponse, ChangeMovie
import sqlite3

router = APIRouter()

@router.get("/movies")
def movies(watched: bool | None = None):
    if watched is None:
        conn = get_connection()
        conn.row_factory = sqlite3.Row
        c = conn.cursor()
        c.execute("SELECT * FROM movies")
        movies = [dict(row) for row in c.fetchall()]
        conn.close()
        return movies
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM movies WHERE watched = ?", (watched,))
    movies = [dict(row) for row in c.fetchall()]
    conn.close()
    return movies

@router.get("/movies/{movie_id}")
def movie(movie_id: int):
    conn = get_connection()
    c = conn.cursor()
    c.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
    movie = c.fetchone()
    conn.close()
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"id": movie[0],
            "title": movie[1],
            "year": movie[2],
            "watched": movie[3]}



@router.post("/movies", response_model=MovieResponse)
def post_movie(movie: PostMovie):
    conn = get_connection()
    c = conn.cursor()
    c.execute("INSERT INTO movies (title, year, watched) VALUES (?, ?, ?) ", (movie.title, movie.year, False))
    movie_id = c.lastrowid
    conn.commit()
    c.execute("SELECT Watched FROM movies WHERE id = ?", (movie_id,))
    movie_watched = c.fetchone()[0]
    conn.close()
    return {"id": movie_id,
            "title": movie.title,
            "year": movie.year,
            "watched": movie_watched
            }

@router.put("/movies/{movie_id}", response_model=MovieResponse)
def update_movie(movie: ChangeMovie, movie_id: int):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("UPDATE movies SET title = ?, year = ?, watched = ? WHERE id = ?",
              (movie.title, movie.year, movie.watched, movie_id))
    conn.commit()
    c.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
    movie = c.fetchone()
    conn.close()
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return dict(movie)

@router.patch("/movies/{movie_id}", response_model=MovieResponse)
def put_movie(movie: bool, movie_id: int):
    conn = get_connection()
    c = conn.cursor()
    c.execute("UPDATE movies SET watched = ? WHERE id = ?", (movie, movie_id))
    conn.commit()
    c.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
    movie = c.fetchone()
    conn.close()
    if movie is None:
        raise HTTPException(status_code=404, detail="Movie not found")
    return {"id": movie[0],
            "title": movie[1],
            "year": movie[2],
            "watched": movie[3]}

@router.delete("/movies/{movie_id}")
def delete_movie(movie_id: int):
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    c = conn.cursor()
    c.execute("SELECT * FROM movies WHERE id = ?", (movie_id,))
    movie = c.fetchone()

    if movie is None:
        conn.close()
        raise HTTPException(status_code=404, detail="Movie not found")


    c.execute("DELETE FROM movies WHERE id = ?", (movie_id,))
    conn.commit()
    conn.close()

    return {"message": "Movie successfully deleted",
            "id": movie[0],
            "title": movie[1],
            "year": movie[2],
            "watched": movie[3]}