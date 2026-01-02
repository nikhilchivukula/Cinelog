# CineLog Development Guide

## Architecture

### Tech Stack
- **Backend:** FastAPI (Python) + SQLModel + SQLite
- **Frontend:** React + Vite + Tailwind CSS
- **LLM:** Phi-4-mini (local via Ollama)
- **Movie API:** TMDb
- **Database:** SQLite (v1), PostgreSQL (future)

### Key Features
- Natural language parsing (Phi-4-mini via Ollama)
- Movie metadata enrichment (TMDb)
- Dashboard with charts, trends, calendar view
- Single-user local (expandable to multi-user)

## Development Workflow

### Prerequisites
See [SETUP_AND_RUN.md](./SETUP_AND_RUN.md) for full setup.

### Running Locally (3 terminals)

**Terminal 1: Ollama**
```bash
ollama serve
```

**Terminal 2: Backend**
```bash
cd backend
source venv/bin/activate
uvicorn app.main:app --reload
```

**Terminal 3: Frontend**
```bash
cd frontend
npm run dev
```

### Testing Backend API
```bash
cd backend
source venv/bin/activate
python test_api.py
```

## Code Structure

### Backend (`backend/app/`)

```
main.py               # FastAPI app setup, middleware, startup
db.py                 # SQLite + SQLModel config
models.py             # Data models (Movie, Entry, etc.)
config.py             # Pydantic Settings for env vars

services/
  llm_parser.py       # Ollama integration (Phi-4-mini)
  tmdb_lookup.py      # TMDb API client

api/
  entries.py          # POST /api/entries (parse + create)
  movies.py           # GET /api/movies/{tmdb_id}
  dashboard.py        # Stats, genres, platforms, timeline
```

### Frontend (`frontend/src/`)

```
main.jsx              # React entry point
App.jsx               # Navigation, routing
services/
  api.js              # Axios client for backend

pages/
  HomePage.jsx        # Text input + entry creation
  Dashboard.jsx       # Stats cards, charts, timeline

components/
  GenreChart.jsx      # Pie chart (react-chartjs-2)
  PlatformChart.jsx   # Bar chart (react-chartjs-2)

styles/
  index.css           # Tailwind + globals
```

## API Contract

### POST /api/entries
Parse natural language and create entry.

**Request:**
```json
{
  "text": "Watched Inception on Netflix yesterday, loved it! 9/10"
}
```

**Response:**
```json
{
  "id": 1,
  "movie": {
    "id": 1,
    "tmdb_id": 27205,
    "title": "Inception",
    "year": 2010,
    "genres": ["Action", "Sci-Fi", "Thriller"],
    "poster_url": "https://...",
    "imdb_id": "tt1375666",
    "runtime": 148,
    "overview": "..."
  },
  "watched_at": "2025-01-01T10:30:00",
  "platform": "netflix",
  "rating": 9.0,
  "review_text": "loved it",
  "source": "nlp"
}
```

### GET /api/dashboard/stats
Overall statistics.

**Response:**
```json
{
  "total_watched": 5,
  "avg_rating": 8.2,
  "total_unique_movies": 5,
  "total_hours_watched": 12.5
}
```

## LLM Integration (Phi-4-mini)

Located in `backend/app/services/llm_parser.py`.

**How it works:**
1. User inputs natural language text
2. Creates extraction prompt
3. Sends to local Ollama (Phi-4-mini)
4. Parses JSON response
5. Extracts: title, year, platform, rating, review, watched_date

**Customization:**
Edit `EXTRACTION_PROMPT` to improve parsing. Example:
```python
EXTRACTION_PROMPT = """
You are a movie/TV show logging assistant. Extract:
...
"""
```

**Testing locally:**
```python
from app.services import llm_parser
result = llm_parser.extract_movie_info("Watched Inception yesterday, 9/10")
print(result)
```

## TMDb Integration

Located in `backend/app/services/tmdb_lookup.py`.

**Features:**
- Search movie by title + year
- Get full movie details (genres, runtime, IMDb ID, poster, etc.)
- Normalize to Movie model

**Configuration:**
Set `TMDB_API_KEY` in `.env` (free from https://www.themoviedb.org/settings/api)

## Database Schema

### Movie
```
id (int, PK)
tmdb_id (int, unique, indexed)
imdb_id (str, nullable)
title (str)
year (int, nullable)
poster_url (str, nullable)
genres (JSON string)
runtime (int, nullable)
overview (str, nullable)
```

### Entry
```
id (int, PK)
movie_id (int, FK → Movie)
watched_at (datetime)
platform (str)
rating (float, 0-10, nullable)
review_text (str, nullable)
created_at (datetime, auto)
updated_at (datetime, auto)
source (str, "manual" or "nlp")
```

## Future Enhancements

### v1.1 (Near-term)
- [ ] Pagination for entry list
- [ ] Filter/search by date, rating, genre, platform
- [ ] Export watch history (CSV/JSON)
- [ ] Bulk import from watchlist
- [ ] Edit/delete entries UI

### v2.0 (Multi-user)
- [ ] User authentication (JWT + password hashing)
- [ ] User profiles & watchlists
- [ ] Friends' watch history (sharing)
- [ ] Social features (ratings, reviews)
- [ ] Recommendations based on watch history

### v3.0 (Advanced)
- [ ] Mobile app (React Native)
- [ ] PostgreSQL migration
- [ ] Advanced analytics (yearly trends, binge patterns)
- [ ] AI recommendations (ML model)
- [ ] Streaming availability notifications
- [ ] IMDb/Rotten Tomatoes sync

## Common Tasks

### Add a new API endpoint
1. Create function in `backend/app/api/`
2. Use SQLModel for responses
3. Include in `app.main.py` router

### Improve LLM extraction
1. Edit `EXTRACTION_PROMPT` in `llm_parser.py`
2. Test with `test_api.py`
3. Iterate on prompt

### Add a new dashboard chart
1. Create component in `frontend/src/components/`
2. Add API call in `frontend/src/services/api.js`
3. Fetch data in `Dashboard.jsx`
4. Render with chart.js

### Deploy
1. Backend: Heroku, Render, or Railway
2. Frontend: Vercel or Netlify
3. Database: PostgreSQL (RDS, Supabase, or similar)
4. Ollama: Local instance on server or use cloud LLM fallback

## Debugging Tips

### Backend
- Enable logs: Set `DEBUG=true` in FastAPI
- Test endpoints: http://localhost:8000/docs
- Check `.env` configuration

### Frontend
- Browser console (F12)
- Network tab to see API calls
- Redux DevTools (if added)

### Ollama
- Check Ollama is running: `curl http://localhost:11434/api/tags`
- Test Phi-4-mini: `ollama run phi4:mini`

### TMDb
- Verify API key: Curl request with key

## Resources

- [FastAPI Docs](https://fastapi.tiangolo.com/)
- [SQLModel Docs](https://sqlmodel.tiangolo.com/)
- [React Docs](https://react.dev/)
- [Tailwind CSS](https://tailwindcss.com/)
- [Ollama](https://ollama.ai/)
- [TMDb API](https://www.themoviedb.org/settings/api)
- [Phi-4-mini Model Card](https://huggingface.co/microsoft/phi-4-mini)
