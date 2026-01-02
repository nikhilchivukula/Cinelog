from fastapi import APIRouter, Depends, HTTPException
from sqlmodel import Session, select
from datetime import datetime
from typing import List, Dict, Any

from app.db import get_session
from app.models import Entry, EntryCreateInput, EntryResponse, Movie, MovieResponse
from app.services import llm_parser, tmdb_lookup

router = APIRouter()

def _serialize_entry(entry: Entry, movie: Movie) -> Dict[str, Any]:
    """Convert Entry + Movie to EntryResponse dict."""
    return {
        "id": entry.id,
        "movie": {
            "id": movie.id,
            "tmdb_id": movie.tmdb_id,
            "imdb_id": movie.imdb_id,
            "title": movie.title,
            "year": movie.year,
            "poster_url": movie.poster_url,
            "genres": movie.get_genres(),
            "runtime": movie.runtime,
            "overview": movie.overview,
        } if movie else None,
        "watched_at": entry.watched_at,
        "platform": entry.platform,
        "rating": entry.rating,
        "review_text": entry.review_text,
        "created_at": entry.created_at,
        "source": entry.source,
    }

@router.post("/entries", response_model=EntryResponse)
def create_entry_from_text(input_data: EntryCreateInput, session: Session = Depends(get_session)):
    """
    Parse natural language text and create an entry.
    
    Example input:
    {
      "text": "Watched Inception last night on Netflix, absolutely loved it! 9/10"
    }
    """
    try:
        # 1. Parse text with LLM
        parsed = llm_parser.extract_movie_info(input_data.text)
        
        # 2. Search TMDb for the movie
        tmdb_result = tmdb_lookup.search_movie(parsed["title"], parsed.get("year"))
        if not tmdb_result:
            raise HTTPException(status_code=404, detail=f"Movie '{parsed['title']}' not found in TMDb")
        
        # 3. Get full details and normalize
        tmdb_id = tmdb_result["id"]
        full_details = tmdb_lookup.get_movie_details(tmdb_id)
        if not full_details:
            raise HTTPException(status_code=500, detail="Could not fetch full movie details")
        
        movie_data = tmdb_lookup.normalize_tmdb_to_movie_data(full_details)
        
        # 4. Create or fetch movie in DB
        existing_movie = session.exec(
            select(Movie).where(Movie.tmdb_id == tmdb_id)
        ).first()
        
        if existing_movie:
            movie = existing_movie
        else:
            movie = Movie(**movie_data)
            session.add(movie)
            session.commit()
            session.refresh(movie)
        
        # 5. Create entry
        watched_at = parsed.get("watched_date")
        if watched_at:
            try:
                watched_at = datetime.fromisoformat(watched_at)
            except:
                watched_at = datetime.utcnow()
        else:
            watched_at = datetime.utcnow()
        
        entry = Entry(
            movie_id=movie.id,
            watched_at=watched_at,
            platform=parsed.get("platform", "unknown"),
            rating=parsed.get("rating"),
            review_text=parsed.get("review"),
            source="nlp",
        )
        session.add(entry)
        session.commit()
        session.refresh(entry)
        
        return _serialize_entry(entry, movie)
    
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    except Exception as e:
        print(f"Error creating entry: {e}")
        raise HTTPException(status_code=500, detail=f"Error creating entry: {str(e)}")

@router.get("/entries", response_model=List[Dict[str, Any]])
def list_entries(session: Session = Depends(get_session)):
    """Get all entries sorted by watched date (descending)."""
    entries = session.exec(
        select(Entry).order_by(Entry.watched_at.desc())
    ).all()
    
    result = []
    for e in entries:
        movie = session.exec(select(Movie).where(Movie.id == e.movie_id)).first()
        result.append(_serialize_entry(e, movie))
    
    return result

@router.get("/entries/{entry_id}", response_model=Dict[str, Any])
def get_entry(entry_id: int, session: Session = Depends(get_session)):
    """Get a single entry by ID."""
    entry = session.exec(select(Entry).where(Entry.id == entry_id)).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    movie = session.exec(select(Movie).where(Movie.id == entry.movie_id)).first()
    return _serialize_entry(entry, movie)

@router.put("/entries/{entry_id}", response_model=Dict[str, Any])
def update_entry(entry_id: int, updates: dict, session: Session = Depends(get_session)):
    """Update an entry (partial)."""
    entry = session.exec(select(Entry).where(Entry.id == entry_id)).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    for key, value in updates.items():
        if hasattr(entry, key):
            setattr(entry, key, value)
    
    entry.updated_at = datetime.utcnow()
    session.add(entry)
    session.commit()
    session.refresh(entry)
    
    movie = session.exec(select(Movie).where(Movie.id == entry.movie_id)).first()
    return _serialize_entry(entry, movie)

@router.delete("/entries/{entry_id}")
def delete_entry(entry_id: int, session: Session = Depends(get_session)):
    """Delete an entry."""
    entry = session.exec(select(Entry).where(Entry.id == entry_id)).first()
    if not entry:
        raise HTTPException(status_code=404, detail="Entry not found")
    
    session.delete(entry)
    session.commit()
    
    return {"message": "Entry deleted"}
