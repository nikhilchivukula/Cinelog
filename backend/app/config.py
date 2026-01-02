from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    TMDB_API_KEY: str
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "phi4:mini"
    DATABASE_URL: str = "sqlite:///./cinelog.db"
    
    class Config:
        env_file = ".env"

settings = Settings()
