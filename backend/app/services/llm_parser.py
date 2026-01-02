"""
LLM Parser Service
Extracts movie/show info from natural language text using Ollama.
Supports multiple models with regex fallback.
"""
import json
import re
import requests
from typing import Optional, Dict, Any
from app.config import settings

EXTRACTION_PROMPT = """Extract movie/TV show info from this text. Return ONLY valid JSON.

Text: "{text}"

JSON format:
{{"title": "<movie title>", "year": <year or null>, "platform": "<netflix/theater/etc or ''>", "rating": <0-10 or 5>, "review": "<sentiment or ''>"}}

IMPORTANT: Return ONLY the JSON object, nothing else. If no movie found, return null."""

def get_available_model() -> str:
    """Get first available model from Ollama, or return default."""
    try:
        response = requests.get(f"{settings.OLLAMA_BASE_URL}/api/tags", timeout=5)
        response.raise_for_status()
        models = response.json().get("models", [])
        if models:
            model_name = models[0].get("name", settings.OLLAMA_MODEL)
            print(f"Using available model: {model_name}")
            return model_name
    except Exception as e:
        print(f"Could not fetch available models: {e}")
    
    return settings.OLLAMA_MODEL

def parse_with_ollama(text: str) -> Optional[Dict[str, Any]]:
    """
    Parse user text using local Ollama.
    Tries configured model first, then falls back to any available model.
    """
    try:
        # Try to get available model
        model = get_available_model()
        prompt = EXTRACTION_PROMPT.format(text=text)
        
        response = requests.post(
            f"{settings.OLLAMA_BASE_URL}/api/generate",
            json={
                "model": model,
                "prompt": prompt,
                "stream": False,
                "temperature": 0.2,  # Very low for JSON extraction
            },
            timeout=60,  # Longer timeout for first model pull
        )
        response.raise_for_status()
        
        result = response.json()
        generated_text = result.get("response", "").strip()
        
        print(f"[LLM Response] {generated_text[:200]}")  # Log first 200 chars
        
        # Try to parse JSON from response
        if "null" in generated_text.lower() and "{" not in generated_text:
            return None
        
        # Extract JSON object
        json_start = generated_text.find("{")
        json_end = generated_text.rfind("}") + 1
        
        if json_start >= 0 and json_end > json_start:
            json_str = generated_text[json_start:json_end]
            try:
                data = json.loads(json_str)
                return data if data else None
            except json.JSONDecodeError as je:
                print(f"JSON parse error: {je}, text: {json_str}")
                return None
        
        return None
    except requests.exceptions.Timeout:
        print("Ollama request timeout - model may be downloading")
        return None
    except Exception as e:
        print(f"Error parsing with Ollama: {e}")
        return None

# def parse_with_regex(text: str) -> Optional[Dict[str, Any]]:
#     """
#     Simple regex-based fallback parser.
#     Handles patterns like: "Watched/Saw [Title] on [Platform], [Rating]/10"
#     DISABLED - LLM only mode
#     """
#     try:
#         # Extract rating (e.g., "7/10", "9.5/10")
#         rating_match = re.search(r'(\d+(?:\.\d+)?)\s*(?:/\s*10)?', text)
#         rating = float(rating_match.group(1)) if rating_match else None
#         
#         # Extract platform (netflix, hbo, theater, etc.)
#         platform_match = re.search(r'(?:on|at)\s+(netflix|hbo|amazon|disney|hulu|theater|cinema|prime|tv)', text, re.IGNORECASE)
#         platform = platform_match.group(1).lower() if platform_match else "unknown"
#         
#         # Try to extract movie title (between "watched/saw/just saw" and "on/at/yesterday/today")
#         # Patterns: "watched X on Y", "saw X at Y", "just saw X", "finished X"
#         title_patterns = [
#             r'(?:watched|saw|just\s+saw|finished|just\s+finished)\s+([^,]+?)(?:\s+(?:on|at|yesterday|today|last|this|a|the)\s+|\s+\d+|,)',
#             r'(?:watched|saw|just\s+saw|finished|just\s+finished)\s+([^,]+?)$',
#         ]
#         
#         title = None
#         for pattern in title_patterns:
#             title_match = re.search(pattern, text, re.IGNORECASE)
#             if title_match:
#                 title = title_match.group(1).strip()
#                 # Clean up title
#                 title = re.sub(r'\s+(?:yesterday|today|last\s+\w+|this\s+\w+|a|the)$', '', title, flags=re.IGNORECASE)
#                 title = title.strip()
#                 
#                 if len(title) > 1 and title.lower() not in ['a', 'the']:
#                     break
#         
#         if title and len(title) > 1:
#             return {
#                 "title": title,
#                 "year": None,
#                 "platform": platform,
#                 "rating": rating,
#                 "review": text,
#                 "watched_date": None,
#                 "episode": None,
#             }
#         
#         return None
#     except Exception as e:
#         print(f"Regex parse error: {e}")
#         return None

def extract_movie_info(text: str) -> Dict[str, Any]:
    """
    High-level extraction interface.
    LLM-only mode (regex fallback disabled for testing).
    Returns dict with title, year, platform, rating, review, etc.
    Raises ValueError if no movie title could be extracted.
    """
    # Try LLM only - no fallback
    parsed = parse_with_ollama(text)
    
    # # Fallback to regex if LLM fails or returns no data
    # if not parsed or not parsed.get("title"):
    #     print("[Parser] LLM failed, trying regex fallback")
    #     parsed = parse_with_regex(text)
    
    if not parsed:
        raise ValueError(f"LLM returned no data. Try: 'Watched [Movie Title] on [Platform], [Rating]/10'")
    
    title = parsed.get("title")
    if not title or title.lower() == "null" or title.strip() == "":
        raise ValueError(f"Could not extract movie title from: {text}. Try: 'Watched [Movie Title] on [Platform], [Rating]/10'")
    
    return {
        "title": str(title).strip(),
        "year": parsed.get("year"),
        "platform": parsed.get("platform", "unknown"),
        "rating": parsed.get("rating"),
        "review": parsed.get("review"),
        "watched_date": parsed.get("watched_date"),
        "episode": parsed.get("episode"),
    }
