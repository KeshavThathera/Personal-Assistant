from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional

class Settings(BaseSettings):
    GEMINI_API_KEY: str
    AI_MODEL_PROVIDER: str = "gemini"  # or "ollama"
    OLLAMA_BASE_URL: str = "http://localhost:11434"
    OLLAMA_MODEL: str = "llama3"
    
    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()
