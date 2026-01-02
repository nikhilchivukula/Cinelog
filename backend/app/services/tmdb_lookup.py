"""
TMDb Lookup Service
Search and fetch movie/TV show info from The Movie Database.
"""
import requests
from typing import Optional, Dict, Any
import json
from app.config import settings

TMDB_BASE_URL = "https://api.themoviedb.org/3"
HEADERS = {"accept": "application/json"}

def search_movie(title: str, year: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Search for a movie by title and optional year.
    Returns best match or None.
    """
    try:
        params = {
            "api_key": settings.TMDB_API_KEY,
            "query": title,
        }
        if year:
            params["year"] = year
        
        response = requests.get(
            f"{TMDB_BASE_URL}/search/movie",
            params=params,
            headers=HEADERS,
            timeout=10,
        )
        response.raise_for_status()
        
        results = response.json().get("results", [])
        if results:
            return results[0]  # Return best match
        return None
    except Exception as e:
        print(f"Error searching TMDb: {e}")
        return None

def get_movie_details(tmdb_id: int) -> Optional[Dict[str, Any]]:
    """
    Fetch full movie details from TMDb by ID.
    """
    try:
        params = {"api_key": settings.TMDB_API_KEY}
        response = requests.get(
            f"{TMDB_BASE_URL}/movie/{tmdb_id}",
            params=params,
            headers=HEADERS,
            timeout=10,
        )
        response.raise_for_status()
        return response.json()
    except Exception as e:
        print(f"Error fetching movie details: {e}")
        return None

def search_tv(title: str, year: Optional[int] = None) -> Optional[Dict[str, Any]]:
    """
    Search for a TV show by title and optional year.
    """
    try:
        params = {
            "api_key": settings.TMDB_API_KEY,
            "query": title,
        }
        if year:
            params["first_air_date_year"] = year
        
        response = requests.get(
            f"{TMDB_BASE_URL}/search/tv",
            params=params,
            headers=HEADERS,
            timeout=10,
        )
        response.raise_for_status()
        
        results = response.json().get("results", [])
        if results:
            return results[0]
        return None
    except Exception as e:
        print(f"Error searching TMDb for TV: {e}")
        return None

def normalize_tmdb_to_movie_data(tmdb_data: Dict[str, Any]) -> Dict[str, Any]:
    """
    Convert TMDb response to our Movie model fields.
    """
    genres = [g["name"] for g in tmdb_data.get("genres", [])]
    
    return {
        "tmdb_id": tmdb_data["id"],
        "imdb_id": tmdb_data.get("imdb_id"),
        "title": tmdb_data.get("title") or tmdb_data.get("name"),
        "year": tmdb_data.get("release_date")[:4] if tmdb_data.get("release_date") else None,
        "poster_url": f"https://image.tmdb.org/t/p/w500{tmdb_data.get('poster_path')}" if tmdb_data.get("poster_path") else None,
        "genres": json.dumps(genres),
        "runtime": tmdb_data.get("runtime"),
        "overview": tmdb_data.get("overview"),
    }
