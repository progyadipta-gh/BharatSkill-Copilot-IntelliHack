from pydantic_settings import BaseSettings
from typing import ClassVar
from dotenv import load_dotenv
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")

load_dotenv(ENV_PATH)


class Settings(BaseSettings):

    DATABASE_URL: str = os.getenv("DATABASE_URL")

    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # LLM Configuration
    OPENAI_API_KEY: str = os.getenv("OPENAI_API_KEY")
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY")
    LLM_MODEL: str = os.getenv("LLM_MODEL", "gpt-4o-mini")
    TEMPERATURE: float = 0.7
    MAX_TOKENS: int = 2048

    
    # Server
    DEBUG: bool = False
    BACKEND_URL: str = "http://localhost:8000"
    FRONTEND_URL: str = "http://localhost:3000"
    
    # API Configuration
    API_GATEWAY_SECRET: str = os.getenv("API_GATEWAY_SECRET")
    MAX_CHAT_HISTORY: int = 50
    EMBEDDING_MODEL: str = "text-embedding-3-small"

    ENV: str = os.getenv("ENV", "development")
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
