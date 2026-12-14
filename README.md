# MediExplain AI

MediExplain AI is a Streamlit application for educational analysis of PDF and image-based laboratory reports. It extracts report text with PyMuPDF or Tesseract OCR, identifies structured values, uses Groq-hosted Llama models for explanation, stores report history in SQLite, and generates downloadable PDF summaries.

## Setup

```powershell
python -m venv .venv
.\\.venv\\Scripts\\Activate.ps1
python -m pip install -r requirements.txt
```

Add a valid Groq API key and model in `.env`:

```text
GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=openai/gpt-oss-20b
```

Tesseract OCR must be installed and available on the system `PATH` for scanned documents.

## Run

```powershell
streamlit run app.py
```

Optional FastAPI backend:

```powershell
uvicorn api.main:app --reload
```

## Tests

```powershell
pytest -q
```

## Medical safety

This project is for educational and informational purposes. It does not diagnose diseases, prescribe medications, or replace professional medical advice.
