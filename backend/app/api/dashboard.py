"""
Dashboard API endpoints
- GET /api/dashboard/stats: Overall stats
- GET /api/dashboard/timeline: Entries grouped by date
- GET /api/dashboard/genres: Genre breakdown
- GET /api/dashboard/platforms: Platform breakdown
"""
from fastapi import APIRouter, Depends
from sqlmodel import Session, select, func
from datetime import datetime, timedelta
from collections import defaultdict
import json

from app.db import get_session
from app.models import Entry, Movie

router = APIRouter()

@router.get("/dashboard/stats")
def get_stats(session: Session = Depends(get_session)):
    """Overall statistics."""
    entries = session.exec(select(Entry)).all()
    
    if not entries:
        return {
            "total_watched": 0,
            "avg_rating": 0,
            "total_unique_movies": 0,
            "total_hours_watched": 0,
        }
    
    ratings = [e.rating for e in entries if e.rating is not None]
    
    total_hours = 0
    for entry in entries:
        movie = session.exec(select(Movie).where(Movie.id == entry.movie_id)).first()
        if movie and movie.runtime:
            total_hours += movie.runtime / 60
    
    return {
        "total_watched": len(entries),
        "avg_rating": sum(ratings) / len(ratings) if ratings else 0,
        "total_unique_movies": len(set(e.movie_id for e in entries)),
        "total_hours_watched": round(total_hours, 1),
    }

@router.get("/dashboard/timeline")
def get_timeline(session: Session = Depends(get_session)):
    """Entries grouped by date."""
    entries = session.exec(
        select(Entry).order_by(Entry.watched_at.desc())
    ).all()
    
    timeline = defaultdict(list)
    for entry in entries:
        date = entry.watched_at.date().isoformat()
        movie = session.exec(select(Movie).where(Movie.id == entry.movie_id)).first()
        timeline[date].append({
            "id": entry.id,
            "title": movie.title if movie else "Unknown",
            "year": movie.year if movie else None,
            "poster_url": movie.poster_url if movie else None,
            "genres": movie.get_genres() if movie else [],
            "runtime": movie.runtime if movie else None,
            "overview": movie.overview if movie else None,
            "rating": entry.rating,
            "platform": entry.platform,
            "review": entry.review_text,
            "watched_at": entry.watched_at.isoformat(),
        })
    
    return dict(timeline)

@router.get("/dashboard/genres")
def get_genres(session: Session = Depends(get_session)):
    """Genre breakdown."""
    entries = session.exec(select(Entry)).all()
    
    genre_counts = defaultdict(int)
    for entry in entries:
        movie = session.exec(select(Movie).where(Movie.id == entry.movie_id)).first()
        if movie:
            genres = movie.get_genres()
            for genre in genres:
                genre_counts[genre] += 1
    
    return sorted(
        [{"genre": g, "count": c} for g, c in genre_counts.items()],
        key=lambda x: x["count"],
        reverse=True
    )

@router.get("/dashboard/platforms")
def get_platforms(session: Session = Depends(get_session)):
    """Platform breakdown."""
    entries = session.exec(select(Entry)).all()
    
    platform_counts = defaultdict(int)
    for entry in entries:
        if entry.platform:  # Only count entries with a platform
            platform_counts[entry.platform] += 1
    
    return sorted(
        [{"platform": p, "count": c} for p, c in platform_counts.items()],
        key=lambda x: x["count"],
        reverse=True
    )
