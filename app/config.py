# app/config.py
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    # Security
    API_SECRET_KEY: str = "change_me_to_your_chosen_secret"
    
    # LLM Settings
    GROQ_API_KEY: str = ""

    # Optional: preferred Groq model name. Set this in your .env to override.
    GROQ_MODEL: str = "llama-3.3-70b-versatile"
    
    # Callback
    GUVI_CALLBACK_URL: str = "https://hackathon.guvi.in/api/updateHoneyPotFinalResult"
    
    # Base URL for self-ping (set in .env for production)
    BASE_URL: str = ""

    class Config:
        env_file = ".env"
        extra = "ignore"  # Ignore extra fields in .env (like BASE_URL for tests)

settings = Settings()