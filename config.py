import os
import streamlit as st
from pathlib import Path
from dotenv import load_dotenv

ROOT_DIR = Path(__file__).resolve().parent
load_dotenv(ROOT_DIR / ".env")


def get_secret(key, default=""):
    try:
        return st.secrets.get(key, os.getenv(key, default))
    except Exception:
        return os.getenv(key, default)


GROQ_API_KEY = get_secret("GROQ_API_KEY")
GROQ_MODEL = get_secret("GROQ_MODEL", "openai/gpt-oss-20b")

BEYOND_PRESENCE_API_KEY = get_secret("BEYOND_PRESENCE_API_KEY")

APP_NAME = "MediExplain AI"

SUPPORTED_PDF_TYPES = ("pdf",)
SUPPORTED_IMAGE_TYPES = ("jpg", "jpeg", "png")

MAX_UPLOAD_SIZE_MB = int(get_secret("MAX_UPLOAD_SIZE_MB", "20"))
MAX_UPLOAD_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
