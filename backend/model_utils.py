import os 
from sqlalchemy import create_engine
from sqlalchemy.engine import make_url
from openai import OpenAI
import resend

# Only load .env if we are not in a CI environment to prevent overriding GitHub Secrets
if not os.getenv("GITHUB_ACTIONS"):
    try:
        from dotenv import load_dotenv
        load_dotenv()
    except ImportError:
        pass

def get_tinyfish_client():
    try: 
        tinyfish_api_key = os.getenv("TINYFISH_API_KEY")
        return tinyfish_api_key
    except Exception as e:
        print(f"Error getting tinyfish api key: {e}")
        return None

def get_neon_client():
    try:
        neon_database_url = os.getenv("NEON_DATABASE_URL")
        if not neon_database_url:
            raise ValueError("NEON_DATABASE_URL is not set or is empty.")
        database_url = make_url(neon_database_url)
        if database_url.drivername in {"postgres", "postgresql"}:
            database_url = database_url.set(drivername="postgresql+psycopg2")
        return create_engine(database_url)
    except Exception as e:
        print(f"Error getting database engine: {e}")
        return None

def get_model_client():
    """Create a client for Meta Model API (OpenAI-compatible)."""
    try:
        model_api_key = os.getenv("MODEL_API_KEY")
        if not model_api_key:
            raise ValueError("MODEL_API_KEY is not set or is empty.")
        return OpenAI(api_key=model_api_key, base_url="https://api.meta.ai/v1")
    except Exception as e:
        print(f"Error getting Meta Model API client: {e}")
        return None

def get_resend_client():
    try:
        resend_api_key = os.getenv("RESEND_API_KEY")
        resend.api_key = resend_api_key
        return resend
    except Exception as e:
        print(f"Error getting resend client: {e}")
        return None
