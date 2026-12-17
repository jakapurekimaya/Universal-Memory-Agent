from pydantic import model_validator
from pydantic_settings import BaseSettings
from typing import List, Optional
from pathlib import Path

# Support .env in backend/ (preferred for local + Docker) or project root
BACKEND_ENV = Path(__file__).resolve().parents[2] / ".env"
ROOT_ENV = Path(__file__).resolve().parents[3] / ".env"
ENV_FILE = BACKEND_ENV if BACKEND_ENV.exists() else ROOT_ENV


class Settings(BaseSettings):
    # Supabase
    SUPABASE_URL: str = ""
    SUPABASE_KEY: str = ""
    SUPABASE_SERVICE_KEY: Optional[str] = None
    SUPABASE_ANON_KEY: Optional[str] = None

    # Free API Keys (direct config - no database needed for simple setup)
    GROQ_API_KEY: Optional[str] = None
    GOOGLE_API_KEY: Optional[str] = None  # Google AI Studio (Gemini)
    GEMINI_API_KEY: Optional[str] = None
    COHERE_API_KEY: Optional[str] = None
    TOGETHER_API_KEY: Optional[str] = None
    OPENROUTER_API_KEY: Optional[str] = None

    # Server
    BACKEND_HOST: str = "0.0.0.0"
    BACKEND_PORT: int = 8000

    # CORS - add your Vercel domain after deployment
    CORS_ORIGINS: List[str] = [
        "http://localhost:5173",
        "http://localhost:3000",
        "https://*.vercel.app",
    ]

    # Security
    SECRET_KEY: str = "change-this-in-production"
    ALGORITHM: str = "HS256"

    @model_validator(mode="after")
    def _resolve_key_aliases(self) -> "Settings":
        # Prefer server-side service key in the backend; fall back to SUPABASE_KEY / anon key
        if not self.SUPABASE_KEY:
            self.SUPABASE_KEY = (
                self.SUPABASE_SERVICE_KEY or self.SUPABASE_ANON_KEY or ""
            )
        if not self.GOOGLE_API_KEY and self.GEMINI_API_KEY:
            self.GOOGLE_API_KEY = self.GEMINI_API_KEY
        return self

    class Config:
        env_file = str(ENV_FILE)
        case_sensitive = True
        extra = "ignore"


settings = Settings()
