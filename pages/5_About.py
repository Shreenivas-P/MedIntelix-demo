import streamlit as st

st.set_page_config(page_title="About - MediExplain AI", page_icon="ℹ️", layout="wide")

st.title("About MediExplain AI")
st.write(
    "MediExplain AI is an educational medical report understanding application "
    "that combines document extraction, structured parsing, Groq-hosted Llama models, "
    "and a context-aware chatbot."
)

st.subheader("Technology stack")
st.markdown(
    """
    - Python and Streamlit
    - Groq API and configurable Llama models
    - PyMuPDF and Tesseract OCR
    - Pillow and Pandas
    - SQLite and Pydantic
    - ReportLab
    - Optional FastAPI backend
    """
)

st.subheader("Application workflow")
st.markdown(
    """
    Upload → validate → extract text → clean text → identify structured values →
    explain with Groq → save history → chat with report context → download PDF
    """
)

st.subheader("Developer information")
st.markdown("This project is designed as a modular Generative AI and document understanding application.")

st.subheader("Medical disclaimer")
st.error(
    "MediExplain AI does not provide diagnoses or treatment recommendations. "
    "Laboratory values require interpretation by qualified professionals, especially "
    "when symptoms, clinical history, or complex findings are involved."
)
