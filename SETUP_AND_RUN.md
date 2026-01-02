# CineLog Setup & Run Guide

Complete instructions for running CineLog v1 locally.

## Prerequisites

### Required
- **Python 3.10+** - [Download](https://www.python.org/downloads/)
- **Node.js 18+** - [Download](https://nodejs.org/)
- **Ollama** - [Download](https://ollama.ai/)
- **TMDb API Key** - [Get Free](https://www.themoviedb.org/settings/api)

### Verify installations
```bash
python3 --version  # Should be 3.10+
node --version     # Should be 18+
ollama --version   # Should be installed
```

## Step 1: Setup Ollama + Phi-4-mini (Local SLM)

This runs in a separate terminal and must be available for the app to work.

```bash
# Pull the model (first time only, ~2GB)
ollama pull phi4:mini

# Run Ollama server (keep this running in a separate terminal)
ollama serve
```

Ollama will start at `http://localhost:11434` by default. Leave this terminal open.

## Step 2: Backend Setup

Open a new terminal (keep Ollama running in another):

```bash
cd /Users/nikhilchivukula/Code/Cinelog/backend

# Create virtual environment
python3 -m venv venv

# Activate it
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python scripts/init_db.py
```

### Configure Environment

Create a `.env` file in `backend/` (or copy from `.env.example`):

```bash
TMDB_API_KEY=your_actual_tmdb_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=phi4:mini
DATABASE_URL=sqlite:///./cinelog.db
```

**To get your TMDb API key:**
1. Visit https://www.themoviedb.org/settings/api
2. Create an account (free)
3. Request an API key (free tier available)
4. Copy your key into `.env`

### Start Backend Server

```bash
# From backend/ directory with venv activated
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

You should see:
```
Uvicorn running on http://127.0.0.1:8000
```

**API Docs:** http://localhost:8000/docs (interactive Swagger UI)

## Step 3: Frontend Setup

Open a third terminal:

```bash
cd /Users/nikhilchivukula/Code/Cinelog/frontend

# Install dependencies
npm install

# Start dev server
npm run dev
```

You should see:
```
VITE v5.x.x  ready in XXX ms

➜  Local:   http://localhost:5173/
```

**Frontend:** http://localhost:5173

## Step 4: Test the App

1. **Homepage (Log a Movie)**
   - Go to http://localhost:5173
   - Type something like:
     ```
     Watched Inception on Netflix yesterday, absolutely amazing! 9/10
     ```
   - Click "Log Movie"
   - You should see a success confirmation

2. **Dashboard (Charts & Stats)**
   - Click "Dashboard" in the top nav
   - View your watch history, genre breakdown, platforms, and stats

## Architecture Overview

### Backend (FastAPI)

```
app/
├── main.py           # FastAPI app, routes
├── db.py             # SQLite database
├── models.py         # Data models (Movie, Entry, etc.)
├── config.py         # Environment config
├── services/
│   ├── llm_parser.py      # Phi-4-mini integration (via Ollama)
│   └── tmdb_lookup.py     # TMDb API integration
└── api/
    ├── entries.py        # POST /api/entries (parse & create)
    ├── movies.py         # GET /api/movies/{tmdb_id}
    └── dashboard.py      # GET /api/dashboard/* (stats, charts, etc.)
```

### Frontend (React + Vite + Tailwind)

```
src/
├── main.jsx          # React entry point
├── App.jsx           # Navigation & routing
├── pages/
│   ├── HomePage.jsx      # Text box for logging
│   └── Dashboard.jsx     # Charts, stats, timeline
├── components/
│   ├── GenreChart.jsx    # Pie chart for genres
│   └── PlatformChart.jsx # Bar chart for platforms
├── services/
│   └── api.js           # Axios client for backend
└── styles/
    └── index.css        # Tailwind base styles
```

## API Endpoints

### Create Entry (Parse Natural Language)
```bash
POST /api/entries
Content-Type: application/json

{
  "text": "Watched Inception on Netflix last night, 9/10 loved it"
}

Response:
{
  "id": 1,
  "movie": {
    "id": 1,
    "tmdb_id": 27205,
    "title": "Inception",
    "year": 2010,
    "genres": ["Action", "Sci-Fi"],
    "poster_url": "https://image.tmdb.org/...",
    ...
  },
  "watched_at": "2025-01-01T...",
  "platform": "netflix",
  "rating": 9.0,
  "review_text": "loved it",
  "source": "nlp"
}
```

### List Entries
```bash
GET /api/entries
```

### Dashboard Stats
```bash
GET /api/dashboard/stats
GET /api/dashboard/genres
GET /api/dashboard/platforms
GET /api/dashboard/timeline
```

## Troubleshooting

### "Could not connect to Ollama"
- Ensure Ollama is running: `ollama serve`
- Check OLLAMA_BASE_URL in `.env` is correct

### "Movie not found"
- TMDb search failed; try a more specific title
- Ensure TMDB_API_KEY is valid in `.env`

### Frontend shows "Failed to load dashboard"
- Backend might not be running; check http://localhost:8000/docs
- Check browser console (F12) for CORS or connection errors

### Import errors in backend
- Ensure venv is activated: `source venv/bin/activate`
- Reinstall: `pip install -r requirements.txt`

## Next Steps

### For Development
- Add tests (pytest for backend, Jest for frontend)
- Improve LLM prompts for better entity extraction
- Add pagination to entry list
- Add filters (by date, rating, platform, genre)

### For Deployment
- Switch to PostgreSQL (instead of SQLite)
- Add multi-user authentication (JWT)
- Deploy backend on Heroku, Render, or similar
- Deploy frontend on Vercel, Netlify
- Use a remote Ollama instance or OpenAI as fallback

## File Structure

```
Cinelog/
├── README.md               # Main project overview
├── SETUP_AND_RUN.md       # This file
├── .gitignore
├── backend/
│   ├── .env               # Environment variables (don't commit)
│   ├── .env.example       # Template for .env
│   ├── requirements.txt   # Python dependencies
│   ├── venv/              # Virtual environment (don't commit)
│   ├── cinelog.db         # SQLite database (don't commit)
│   ├── app/               # FastAPI application
│   └── scripts/
│       └── init_db.py     # Database initialization
├── frontend/
│   ├── package.json       # Node dependencies
│   ├── node_modules/      # Installed packages (don't commit)
│   ├── vite.config.js     # Vite configuration
│   ├── tailwind.config.js # Tailwind CSS config
│   ├── index.html         # HTML entry point
│   └── src/               # React source code
```

## Support

For issues or questions:
1. Check API docs: http://localhost:8000/docs
2. Check browser console: F12 → Console tab
3. Check backend logs: Look at terminal where `uvicorn` is running
4. Check Ollama logs: Look at terminal where `ollama serve` is running
