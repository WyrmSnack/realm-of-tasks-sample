"""
Shared utilities for AI-Assisted Programming Workshop notebooks.
Loads .env from workshop root; provides helpers for LLM setup.
"""
import os
from pathlib import Path

def get_workshop_root() -> Path:
    """Find workshop root (directory containing this file)."""
    return Path(__file__).resolve().parent

def load_env():
    """Load .env from workshop root."""
    root = get_workshop_root()
    env_path = root / ".env"
    if env_path.exists():
        try:
            from dotenv import load_dotenv
            load_dotenv(env_path)
        except ImportError:
            pass

def get_api_key(name: str, default: str = "") -> str:
    """Get API key from environment."""
    load_env()
    return os.environ.get(name, default)
