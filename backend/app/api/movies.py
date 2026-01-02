"""
Movie API endpoints
- GET /api/movies/{tmdb_id}: Get or fetch movie from TMDb
"""
from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select

from app.db import get_session
from app.models import Movie, MovieResponse
from app.services import tmdb_lookup

router = APIRouter()

@router.get("/movies/{tmdb_id}", response_model=MovieResponse)
def get_or_create_movie(tmdb_id: int, session: Session = Depends(get_session)):
    """
    Get movie from DB or fetch from TMDb and store it.
    """
    # Check if exists in DB
    existing = session.exec(
        select(Movie).where(Movie.tmdb_id == tmdb_id)
    ).first()
    
    if existing:
        return MovieResponse(
            id=existing.id,
            tmdb_id=existing.tmdb_id,
            imdb_id=existing.imdb_id,
            title=existing.title,
            year=existing.year,
            poster_url=existing.poster_url,
            genres=existing.get_genres(),
            runtime=existing.runtime,
            overview=existing.overview,
        )
    
    # Fetch from TMDb
    tmdb_data = tmdb_lookup.get_movie_details(tmdb_id)
    if not tmdb_data:
        raise HTTPException(status_code=404, detail="Movie not found in TMDb")
    
    movie_data = tmdb_lookup.normalize_tmdb_to_movie_data(tmdb_data)
    movie = Movie(**movie_data)
    session.add(movie)
    session.commit()
    session.refresh(movie)
    
    return MovieResponse(
        id=movie.id,
        tmdb_id=movie.tmdb_id,
        imdb_id=movie.imdb_id,
        title=movie.title,
        year=movie.year,
        poster_url=movie.poster_url,
        genres=movie.get_genres(),
        runtime=movie.runtime,
        overview=movie.overview,
    )
