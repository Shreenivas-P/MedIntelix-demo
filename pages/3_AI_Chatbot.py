import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from database.db import get_report, init_database, save_chat
from modules.chatbot import answer_question
from utils.session_manager import initialize_session

st.set_page_config(page_title="AI Chatbot - MediExplain AI", page_icon="💬", layout="wide")
initialize_session()
init_database()

st.title("AI Chatbot")
st.caption("Ask follow-up questions using the selected report context.")

if not st.session_state.get("extracted_text"):
    st.info("Analyze a report first so the chatbot has report context.")
    st.page_link("pages/2_Report_Analysis.py", label="Go to Report Analysis", icon="📄")
    st.stop()

context = st.session_state.extracted_text
filename = st.session_state.uploaded_filename or "Selected report"
selected_report = st.session_state.selected_report

for message in st.session_state.chat_history:
    with st.chat_message("user"):
        st.write(message["user_message"])
    with st.chat_message("assistant"):
        st.write(message["ai_response"])

question = st.chat_input("Ask a question about this report")
if question:
    with st.chat_message("user"):
        st.write(question)
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            response = answer_question(
                context,
                question,
                st.session_state.chat_history,
                filename,
            )
        st.write(response)
    turn = {"user_message": question, "ai_response": response}
    st.session_state.chat_history.append(turn)
    if selected_report:
        save_chat(selected_report, question, response)

st.caption(
    "The chatbot uses only the selected report context and may not have information "
    "that is absent from the report."
)
