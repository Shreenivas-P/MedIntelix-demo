from html import escape
import sys
from pathlib import Path

import fitz
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from database.db import init_database, save_report
from modules.image_reader import read_image
from modules.medical_extraction import extract_medical_values
from modules.ocr_processor import extract_text_from_image
from modules.pdf_reader import read_pdf
from modules.report_analysis import analyze_report
from modules.report_generator import generate_report_pdf
from modules.text_cleaner import clean_extracted_text
from utils.file_validator import ValidationError, validate_uploaded_file
from utils.session_manager import initialize_session

st.set_page_config(page_title="Report Analysis - MediExplain AI", page_icon="📄", layout="wide")
initialize_session()
init_database()

st.title("Report Analysis")
st.caption("Upload a report, inspect extracted text, and generate a plain-language analysis.")

uploaded = st.file_uploader("Upload a medical report", type=["pdf", "jpg", "jpeg", "png"])

if uploaded:
    try:
        file_type = validate_uploaded_file(uploaded)
        st.markdown(
            f"Selected file: <span style='color:#D4AF37;font-weight:700;'>"
            f"{escape(uploaded.name)}</span>",
            unsafe_allow_html=True,
        )

        if file_type in ("jpg", "jpeg", "png"):
            image = read_image(uploaded)
            st.image(image, caption="Uploaded report preview", use_container_width=True)
        else:
            pdf_document = fitz.open(stream=uploaded.getvalue(), filetype="pdf")
            if len(pdf_document):
                pix = pdf_document[0].get_pixmap(matrix=fitz.Matrix(1.25, 1.25), alpha=False)
                st.image(pix.tobytes("png"), caption="First-page preview", use_container_width=True)
            pdf_document.close()

        if st.button("Analyze Report", type="primary", use_container_width=True):
            with st.spinner("Extracting and analyzing the report..."):
                if file_type in ("jpg", "jpeg", "png"):
                    image = read_image(uploaded)
                    raw_text = extract_text_from_image(image)
                else:
                    raw_text = read_pdf(uploaded)
                cleaned = clean_extracted_text(raw_text)
                if not cleaned:
                    st.error("No text could be extracted from the document.")
                    st.stop()
                values = extract_medical_values(cleaned, use_ai=True)
                analysis = analyze_report(cleaned, values)
                report_id = save_report(uploaded.name, cleaned, analysis["content"], values)
                st.session_state.extracted_text = cleaned
                st.session_state.medical_values = values
                st.session_state.analysis = analysis
                st.session_state.uploaded_filename = uploaded.name
                st.session_state.selected_report = report_id
                st.session_state.chat_history = []

        if st.session_state.get("extracted_text"):
            st.success("Extraction and analysis completed.")

            tab1, tab2, tab3 = st.tabs(["AI Analysis", "Structured Values", "Extracted Text"])
            with tab1:
                st.markdown(st.session_state.analysis["content"])
            with tab2:
                if st.session_state.medical_values:
                    st.dataframe(st.session_state.medical_values, use_container_width=True)
                else:
                    st.info("No structured medical values were identified. This does not mean that the report is empty.")
            with tab3:
                st.text_area(
                    "Extracted report text",
                    st.session_state.extracted_text,
                    height=320,
                    disabled=True,
                )

            if st.session_state.analysis:
                pdf_path = generate_report_pdf(
                    st.session_state.uploaded_filename,
                    st.session_state.extracted_text,
                    st.session_state.analysis["content"],
                    st.session_state.medical_values,
                )
                with open(pdf_path, "rb") as pdf_file:
                    st.download_button(
                        "Download PDF Summary",
                        data=pdf_file,
                        file_name=pdf_path.name,
                        mime="application/pdf",
                        use_container_width=True,
                    )
    except ValidationError as exc:
        st.error(str(exc))
    except (ValueError, RuntimeError, fitz.FileDataError) as exc:
        st.error(str(exc))
