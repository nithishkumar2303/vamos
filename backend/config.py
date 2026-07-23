import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


class Settings:
    # OpenRouter Configuration
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_BASE_URL = os.getenv(
        "OPENROUTER_BASE_URL",
        "https://openrouter.ai/api/v1"
    )
    AI_MODEL = os.getenv("AI_MODEL")

    # Database Configuration
    DATABASE_URL = os.getenv("DATABASE_URL")
    SUPABASE_URL = os.getenv("SUPABASE_URL")
    SUPABASE_KEY = os.getenv("SUPABASE_KEY")

    # Firebase
    FIREBASE_PROJECT_ID = os.getenv("FIREBASE_PROJECT_ID")

    # Security
    SECRET_KEY = os.getenv("SECRET_KEY")

    # Debug
    DEBUG = os.getenv("DEBUG", "False") == "True"


settings = Settings()