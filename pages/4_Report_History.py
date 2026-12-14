import sys
from pathlib import Path

import pandas as pd
import streamlit as st

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from database.db import delete_report, get_report, get_report_history, init_database
from utils.session_manager import initialize_session

st.set_page_config(page_title="Report History - MediExplain AI", page_icon="🗂️", layout="wide")
initialize_session()
init_database()

st.title("Report History")
st.caption("Review, reopen, compare, or delete previous report records.")

history = get_report_history()
if not history:
    st.info("No analyzed reports have been saved yet.")
    st.page_link("pages/2_Report_Analysis.py", label="Analyze your first report", icon="📄")
    st.stop()

labels = {
    report["report_id"]: f"{report['filename']} - {report['upload_date'][:16].replace('T', ' ')}"
    for report in history
}

selected_ids = st.multiselect(
    "Select reports",
    options=list(labels),
    format_func=lambda report_id: labels[report_id],
)

for report in history:
    with st.expander(labels[report["report_id"]]):
        st.markdown(report["analysis_summary"] or "No saved summary.")
        col1, col2 = st.columns(2)
        if col1.button("Open report", key=f"open_{report['report_id']}"):
            stored = get_report(report["report_id"])
            st.session_state.selected_report = report["report_id"]
            st.session_state.extracted_text = stored["extracted_text"]
            st.session_state.medical_values = [
                {
                    "test_name": value["test_name"],
                    "result": value["result"],
                    "unit": value["unit"],
                    "reference_range": value["reference_range"],
                    "status": value["status"],
                }
                for value in stored["medical_values"]
            ]
            st.session_state.analysis = {"status": "saved", "content": stored["analysis_summary"]}
            st.session_state.uploaded_filename = stored["filename"]
            st.session_state.chat_history = [
                {
                    "user_message": chat["user_message"],
                    "ai_response": chat["ai_response"],
                }
                for chat in stored["chat_history"]
            ]
            st.success("Report loaded. Open the AI Chatbot or Report Analysis page.")
        if col2.button("Delete", key=f"delete_{report['report_id']}"):
            delete_report(report["report_id"])
            st.rerun()

if len(selected_ids) == 2:
    st.subheader("Report Comparison")
    comparison_rows = []
    for report_id in selected_ids:
        report = get_report(report_id)
        for value in report["medical_values"]:
            comparison_rows.append(
                {
                    "Report": report["filename"],
                    "Test": value["test_name"],
                    "Result": value["result"],
                    "Unit": value["unit"],
                    "Reference Range": value["reference_range"],
                    "Status": value["status"],
                }
            )
    if comparison_rows:
        st.dataframe(pd.DataFrame(comparison_rows), use_container_width=True)
    else:
        st.info("No structured values are available for these reports.")
