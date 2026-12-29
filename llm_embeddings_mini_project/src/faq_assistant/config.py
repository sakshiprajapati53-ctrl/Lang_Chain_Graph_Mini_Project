"""Application configuration."""
import os
from dotenv import load_dotenv

load_dotenv()

CHAT_MODEL = os.getenv("CHAT_MODEL", "gemini-3.8-flash")
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "gemini-embedding-001")
TOP_K = int(os.getenv("TOP_K", "3"))
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

def validate_config():
    """TODO 1: Validate required configuration and raise a helpful error."""
    # if gemini api is missing 
    if not GEMINI_API_KEY:
        raise ValueError("Gemini Api key is missing")
    if TOP_K < 1:
        raise ValueError("top k must be atleast 1")

    print("configuration is validate")