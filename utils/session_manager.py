import streamlit as st


def initialize_session():
    defaults = {
        "extracted_text": "",
        "medical_values": [],
        "analysis": None,
        "selected_report": None,
        "chat_history": [],
        "uploaded_filename": None,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value
