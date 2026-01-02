from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.db import create_db_and_tables
from app.api import entries, movies, dashboard

app = FastAPI(title="CineLog API", version="0.1.0")

# CORS for frontend dev
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize DB
@app.on_event("startup")
def on_startup():
    create_db_and_tables()

# Include routers
app.include_router(entries.router, prefix="/api", tags=["entries"])
app.include_router(movies.router, prefix="/api", tags=["movies"])
app.include_router(dashboard.router, prefix="/api", tags=["dashboard"])

@app.get("/health")
def health():
    return {"status": "ok"}
