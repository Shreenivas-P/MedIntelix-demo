import os
from pathlib import Path

from dotenv import load_dotenv


ROOT_DIR = Path(__file__).resolve().parent
load_dotenv(ROOT_DIR / ".env")

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
BEYOND_PRESENCE_API_KEY = os.getenv("BEYOND_PRESENCE_API_KEY", "")

APP_NAME = "MediExplain AI"
SUPPORTED_PDF_TYPES = ("pdf",)
SUPPORTED_IMAGE_TYPES = ("jpg", "jpeg", "png")
MAX_UPLOAD_SIZE_MB = int(os.getenv("MAX_UPLOAD_SIZE_MB", "20"))
MAX_UPLOAD_BYTES = MAX_UPLOAD_SIZE_MB * 1024 * 1024
DATABASE_PATH = ROOT_DIR / "mediexplain.db"
GENERATED_REPORTS_DIR = ROOT_DIR / "generated_reports"
GENERATED_REPORTS_DIR.mkdir(parents=True, exist_ok=True)
