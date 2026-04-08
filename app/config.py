"""Environment configuration."""
import os

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

GEMINI_API_KEY = os.getenv("GEMINI_API_KEY", "").strip()
NEWSAPI_KEY = os.getenv("NEWSAPI_KEY", "").strip()
GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.0-flash").strip()
CACHE_DB_PATH = os.getenv("CACHE_DB_PATH", "cache.db").strip()

try:
    CACHE_TTL_DAYS = int(os.getenv("CACHE_TTL_DAYS", "30"))
except ValueError:
    CACHE_TTL_DAYS = 30
