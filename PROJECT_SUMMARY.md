# CineLog v1 — Project Summary

**Status:** ✅ Ready for GitHub

## What Was Built

A minimal, end-to-end **Cinema Watching Logger** with natural language input powered by local LLM (Phi-4-mini).

### Core Features
1. **Minimalist Homepage** – Single text box for natural language movie/TV logging
   - Example: *"Watched Inception on Netflix yesterday, loved it! 9/10"*
2. **LLM-Powered Extraction** – Local Phi-4-mini (via Ollama) extracts:
   - Movie/TV title
   - Platform (Netflix, theater, etc.)
   - Rating (0-10)
   - Review/feedback
   - Watched date (if mentioned)
3. **Movie Database Integration** – Cross-references with TMDb for:
   - Genre, runtime, poster, IMDb ID
   - Rich metadata stored locally
4. **Dashboard** – Visual insights:
   - Overall stats (total watched, avg rating, hours watched)
   - Genre breakdown (pie chart)
   - Platform distribution (bar chart)
   - Watch history timeline (calendar view)
5. **Single-User Local** – v1 focuses on simplicity; multi-user auth is a v2 feature

## Tech Stack

| Layer | Technologies |
|-------|--------------|
| Backend | FastAPI (Python), SQLModel, SQLite |
| Frontend | React, Vite, Tailwind CSS, Chart.js |
| LLM | Phi-4-mini (local via Ollama) |
| Movie API | TMDb (free tier) |
| Database | SQLite (for v1; PostgreSQL-ready for v2) |

## Project Structure

```
Cinelog/
├── README.md                 # Project overview
├── SETUP_AND_RUN.md         # Complete setup & run guide
├── DEVELOPMENT.md           # Dev guide, architecture, API docs
├── backend/
│   ├── app/
│   │   ├── main.py          # FastAPI app
│   │   ├── models.py        # Data schemas
│   │   ├── db.py            # Database
│   │   ├── config.py        # Settings
│   │   ├── services/        # LLM + TMDb
│   │   └── api/             # Endpoints
│   ├── scripts/init_db.py   # DB setup
│   ├── requirements.txt
│   ├── .env.example
│   └── test_api.py          # API tests
├── frontend/
│   ├── src/
│   │   ├── pages/           # HomePage, Dashboard
│   │   ├── components/      # Charts
│   │   └── services/        # API client
│   └── package.json
└── .gitignore
```

## How to Run (Quick Start)

### 1. Prerequisites
- Python 3.10+
- Node.js 18+
- Ollama
- TMDb API key (free)

### 2. Setup Ollama (Terminal 1)
```bash
ollama pull phi4:mini
ollama serve
```

### 3. Backend (Terminal 2)
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Create .env with your TMDb API key
echo "TMDB_API_KEY=your_key_here" > .env
echo "OLLAMA_BASE_URL=http://localhost:11434" >> .env
echo "OLLAMA_MODEL=phi4:mini" >> .env
echo "DATABASE_URL=sqlite:///./cinelog.db" >> .env

python scripts/init_db.py
uvicorn app.main:app --reload
```

### 4. Frontend (Terminal 3)
```bash
cd frontend
npm install
npm run dev
```

### 5. Test
- Homepage: http://localhost:5173
- Backend docs: http://localhost:8000/docs
- Log an entry: *"Watched Dune on theater last weekend, epic! 8/10"*

See [SETUP_AND_RUN.md](./SETUP_AND_RUN.md) for detailed instructions.

## API Endpoints

### Create Entry (Parse + Store)
```
POST /api/entries
{ "text": "Watched Inception on Netflix..." }
→ Returns entry with movie metadata
```

### List Entries
```
GET /api/entries
→ Returns all entries sorted by date
```

### Dashboard
```
GET /api/dashboard/stats
GET /api/dashboard/genres
GET /api/dashboard/platforms
GET /api/dashboard/timeline
```

Full API docs: http://localhost:8000/docs (Swagger UI)

## Key Design Decisions

### 1. Local LLM (Phi-4-mini via Ollama)
✅ **Chosen**
- No API costs
- Privacy (data stays local)
- Fast iteration on prompts
- Easy to swap to cloud LLM if needed

### 2. TMDb for Movie Data
✅ **Chosen**
- Free tier with IMDb cross-reference
- Rich metadata (genres, runtime, posters)
- Reliable API

### 3. SQLite for v1
✅ **Chosen**
- Zero setup complexity
- Perfect for single-user local app
- Easy to migrate to PostgreSQL for v2 (multi-user)

### 4. Minimal Frontend
✅ **Chosen**
- React + Vite (fast dev, quick builds)
- Tailwind CSS (minimal styling, fast)
- Chart.js (simple charts without bloat)

## Known Limitations

- **Single-user only** – No auth in v1 (designed for local use)
- **English-only prompts** – LLM extraction is English-only
- **No image uploads** – Uses TMDb poster URLs
- **No real-time sync** – Refresh page to see updates
- **No mobile app** – Web-only in v1

## Next Steps (v1.1+)

### High Priority (v1.1)
- [ ] Add pagination to entries
- [ ] Filter entries (by date range, platform, genre, rating)
- [ ] Edit/delete entries UI
- [ ] Export data (CSV/JSON)
- [ ] Search entries by title

### Medium Priority (v2.0)
- [ ] Multi-user auth (JWT)
- [ ] User profiles & social features
- [ ] PostgreSQL migration
- [ ] Advanced dashboard filters
- [ ] Mobile app (React Native)

### Nice-to-Have
- [ ] IMDb sync (import watchlist)
- [ ] AI recommendations
- [ ] Streaming availability notifications
- [ ] Yearly/monthly trends
- [ ] Dark mode

## Testing

### Manual Testing
```bash
# Backend API
cd backend && source venv/bin/activate && python test_api.py

# Curl example
curl -X POST http://localhost:8000/api/entries \
  -H "Content-Type: application/json" \
  -d '{"text": "Watched Inception on Netflix, 9/10"}'
```

### Automated Tests (TODO)
- Backend: pytest
- Frontend: Jest + React Testing Library

## Deployment Notes

**For Local v1:**
- Just run the 3 startup commands above
- Data stays in SQLite + Ollama runs locally

**For Public/Production v2:**
1. Backend: Deploy to Heroku, Render, Railway (FastAPI-friendly)
2. Frontend: Deploy to Vercel or Netlify (Vite-friendly)
3. Database: Migrate to PostgreSQL (RDS, Supabase, Render)
4. Ollama: Run locally on server OR use OpenAI/cloud LLM fallback
5. Add authentication (JWT, social login)

## Files to Update Before GitHub

- [ ] `.env` → `.env.example` (don't commit secrets)
- [ ] `README.md` → Already complete
- [ ] `SETUP_AND_RUN.md` → Already complete
- [ ] `DEVELOPMENT.md` → Already complete
- [ ] `.gitignore` → Already complete
- [ ] License → Add LICENSE file (MIT recommended)

## Support & Questions

For detailed setup, troubleshooting, and development:
- See [SETUP_AND_RUN.md](./SETUP_AND_RUN.md)
- See [DEVELOPMENT.md](./DEVELOPMENT.md)
- Check backend docs: http://localhost:8000/docs

---

**Ready for GitHub!** Push to new repo and share.
