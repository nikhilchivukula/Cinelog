from datetime import datetime
from typing import Optional, Dict, Any
from sqlmodel import SQLModel, Field, JSON
import json

class Movie(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    tmdb_id: Optional[int] = Field(default=None, unique=True, index=True)
    imdb_id: Optional[str] = None
    title: str
    year: Optional[int] = None
    poster_url: Optional[str] = None
    genres: Optional[str] = Field(default=None)  # JSON string
    runtime: Optional[int] = None
    overview: Optional[str] = None
    
    def get_genres(self):
        if self.genres:
            return json.loads(self.genres)
        return []

class Entry(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    movie_id: int = Field(foreign_key="movie.id")
    watched_at: datetime
    platform: Optional[str] = None  # "netflix", "theater", "hbo_max", etc.
    rating: Optional[float] = Field(default=None, ge=0, le=10)
    review_text: Optional[str] = None
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)
    source: str = "manual"  # "manual" or "nlp" (if parsed via LLM)

class EntryResponse(SQLModel):
    id: int
    movie: Optional[Dict[str, Any]] = None
    watched_at: datetime
    platform: str
    rating: Optional[float]
    review_text: Optional[str]
    created_at: datetime
    source: str

class EntryCreateInput(SQLModel):
    text: str  # Natural language input for LLM parsing

class MovieResponse(SQLModel):
    id: int
    tmdb_id: int
    imdb_id: Optional[str]
    title: str
    year: Optional[int]
    poster_url: Optional[str]
    genres: Optional[list] = None
    runtime: Optional[int]
    overview: Optional[str]
