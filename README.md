# CineLog – Cinema Watching Logger

Track your movie and TV show watching history with insights, trends, and a beautiful dashboard.

## Features

- **Minimal homepage:** Type natural language (e.g., "Watched Inception last night on Netflix, loved it") to log a movie/TV show.
- **LLM-powered parsing:** Local Phi-4-mini (via Ollama) extracts title, rating, platform, and review from your text.
- **IMDb reference:** Every entry cross-referenced with TMDb for rich movie metadata and IMDb IDs.
- **Dashboard:** Calendar view, charts (watch trends, genre breakdown, ratings), and full entry history.
- **Single-user v1, expandable to multi-user auth.**

## Quick Start

### Prerequisites

- Python 3.10+
- Node.js 18+
- Ollama with Phi-4-mini model (see below)
- TMDb API key (free: https://www.themoviedb.org/settings/api)

### Setup Ollama + Phi-4-mini Locally

If you don't have Ollama, install it from [ollama.ai](https://ollama.ai).

Then pull and run Phi-4-mini:

```bash
ollama pull phi4:mini
ollama serve  # Runs on http://localhost:11434 by default
```

Leave this running in a separate terminal while testing CineLog.

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # or `venv\Scripts\activate` on Windows
pip install -r requirements.txt
```

Create a `.env` file in `backend/`:

```
TMDB_API_KEY=your_tmdb_api_key_here
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=phi4:mini
DATABASE_URL=sqlite:///./cinelog.db
```

Run migrations and start the server:

```bash
python scripts/init_db.py
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

Backend API docs: http://localhost:8000/docs

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend: http://localhost:5173

## Architecture

```
cinelog/
├── backend/
│   ├── app/
│   │   ├── main.py              # FastAPI app
│   │   ├── models.py            # SQLModel schemas
│   │   ├── db.py                # Database setup
│   │   ├── api/
│   │   │   ├── entries.py       # Entry CRUD endpoints
│   │   │   ├── movies.py        # Movie lookup & storage
│   │   │   └── dashboard.py     # Dashboard aggregations
│   │   └── services/
│   │       ├── llm_parser.py    # LLM parsing service
│   │       └── tmdb_lookup.py   # TMDb integration
│   ├── scripts/
│   │   └── init_db.py           # DB initialization
│   ├── requirements.txt
│   └── .env
├── frontend/
│   ├── src/
│   │   ├── main.jsx
│   │   ├── App.jsx              # Routes & layout
│   │   ├── pages/
│   │   │   ├── HomePage.jsx     # Text box entry
│   │   │   └── Dashboard.jsx    # Charts & calendar
│   │   ├── components/
│   │   ├── services/
│   │   │   └── api.js           # Fetch client
│   │   └── styles/
│   ├── package.json
│   └── vite.config.js
└── README.md (this file)
```

## API Endpoints

### Entries
- `POST /api/entries` – Parse text and create entry (via LLM)
- `GET /api/entries` – List all entries
- `GET /api/entries/{id}` – Get single entry
- `PUT /api/entries/{id}` – Update entry
- `DELETE /api/entries/{id}` – Delete entry

### Movies
- `GET /api/movies/{tmdb_id}` – Get or create movie from TMDb

### Dashboard
- `GET /api/dashboard/stats` – Overall stats (watch count, avg rating, etc.)
- `GET /api/dashboard/timeline` – Entries grouped by date
- `GET /api/dashboard/genres` – Genre breakdown
- `GET /api/dashboard/platforms` – Platform breakdown

## Development Notes

- **LLM abstraction:** `services/llm_parser.py` has an interface for swapping local Ollama with other providers (OpenAI, etc.).
- **Database:** SQLite for simplicity; easy migration to PostgreSQL later.
- **Frontend state:** Simple React hooks for v1; consider Redux if complexity grows.

## Next Steps (v1 → v2)

- Multi-user auth (JWT + password hashing)
- Advanced dashboard filters
- Social features (friend's watchlist, recommendations)
- Export/import data
- Mobile app (React Native)

## License

MIT
