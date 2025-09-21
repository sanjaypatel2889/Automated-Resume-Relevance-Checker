"""Project settings using pydantic BaseSettings."""
from pydantic import BaseSettings

class Settings(BaseSettings):
    ENV: str = 'dev'
    EMBED_MODEL: str = 'sentence-transformers/all-MiniLM-L6-v2'

    class Config:
        env_file = '.env'

settings = Settings()
