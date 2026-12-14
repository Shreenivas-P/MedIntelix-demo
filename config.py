```python
import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

# Project directory
ROOT_DIR = Path(__file__).resolve().parent

# Load local environment variables
load_dotenv(ROOT_DIR / ".env")


# Read secrets from Streamlit Cloud or local environment
def get_secret(key, default=""):
    try:
        return st.secrets.get(key, os.getenv(key, default))
    except Exception:
        return os.getenv(key, default)


# Groq AI Configuration
GROQ_API_KEY = get_secret("GROQ_API_KEY")
GROQ_MODEL = get_secret(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

# Beyond Presence Configuration
BEYOND_PRESENCE_API_KEY = get_secret(
    "BEYOND_PRESENCE_API_KEY"
)

# Application Configuration
APP_NAME = "MediExplain AI"

# Supported File Types
SUPPORTED_PDF_TYPES = ("pdf",)
SUPPORTED_IMAGE_TYPES = ("jpg", "jpeg", "png")

# Upload Configuration
MAX_UPLOAD_SIZE_MB = int(
    get_secret("MAX_UPLOAD_SIZE_MB", "20")
)

MAX_UPLOAD_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024

# Database Configuration
DATABASE_PATH = ROOT_DIR / "mediexplain.db"

# Generated Reports Directory
GENERATED_REPORTS_DIR = ROOT_DIR / "generated_reports"
GENERATED_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
```
