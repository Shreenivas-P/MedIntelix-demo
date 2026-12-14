import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from utils.session_manager import initialize_session

st.set_page_config(page_title="Home - MediExplain AI", page_icon="🏠", layout="wide")
initialize_session()

st.title("MediExplain AI")
st.caption("AI-powered medical report analysis and health education")

col1, col2 = st.columns([1, 2])
with col1:
    logo = ROOT / "assets" / "logo.png"
    if logo.exists():
        st.image(str(logo), width=180)
with col2:
    st.markdown(
        """
        ### Understand your medical report
        Upload a PDF or image to extract laboratory values and receive an
        educational, plain-language explanation.
        """
    )
    st.page_link("pages/2_Report_Analysis.py", label="Upload and analyze a report", icon="📄")

st.subheader("How it works")
step1, step2, step3, step4 = st.columns(4)
step1.info("1. Upload\nPDF, JPG, or PNG")
step2.info("2. Extract\nText and OCR")
step3.info("3. Analyze\nGroq and structured values")
step4.info("4. Explore\nChat and download")

st.subheader("Features")
left, right = st.columns(2)
with left:
    st.markdown("- PDF and image upload")
    st.markdown("- Structured test-value extraction")
    st.markdown("- Laboratory range comparison")
with right:
    st.markdown("- Context-aware AI chatbot")
    st.markdown("- Report history and deletion")
    st.markdown("- Downloadable PDF summaries")

st.error(
    "Medical safety disclaimer: this tool provides educational information only, "
    "does not diagnose disease or prescribe treatment, and may make mistakes. "
    "Consult a qualified healthcare professional for medical decisions."
)
