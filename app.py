import sys
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from config import APP_NAME
from database.db import init_database
from utils.session_manager import initialize_session


st.set_page_config(
    page_title=f"{APP_NAME} - Medical Report Analyzer",
    page_icon="🩺",
    layout="wide",
)

init_database()
initialize_session()

st.markdown(
    """
    <style>
    :root {
        --navy: #0B132B;
        --royal: #1C3D70;
        --teal: #14B8A6;
        --white: #F8FAFC;
        --gold: #D4AF37;
        --line: rgba(248, 250, 252, .16);
    }
    [data-testid="stAppViewContainer"] {
        background:
            radial-gradient(ellipse at 92% 0%, rgba(28, 61, 112, .42), transparent 34%),
            var(--navy);
        color: var(--white);
    }
    [data-testid="stHeader"] { background: rgba(11, 19, 43, .94); }
    [data-testid="stSidebar"] {
        background: var(--royal);
        border-right: 1px solid rgba(212, 175, 55, .28);
    }
    .main .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }
    h1, h2, h3 { color: var(--white); letter-spacing: -.02em; }
    h1 { font-weight: 720; padding-bottom: .35rem; }
    .main h1::after {
        content: "";
        display: block;
        width: 48px;
        height: 3px;
        margin-top: 12px;
        border-radius: 2px;
        background: var(--gold);
    }
    [data-testid="stSidebar"] h1::after { display: none; }
    h2, h3 { font-weight: 650; }
    p, li { color: var(--white); line-height: 1.65; }
    [data-testid="stCaptionContainer"] p { color: rgba(248, 250, 252, .82) !important; }
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] p { color: var(--white); }
    [data-testid="stSidebarNav"] a[aria-current="page"] {
        background: rgba(20, 184, 166, .2);
        border-radius: 10px;
        border-left: 3px solid var(--gold);
    }
    [data-testid="stSidebarNav"] a {
        border-radius: 10px;
        color: var(--white);
    }
    div.stButton > button,
    a[data-testid="stPageLink-Anchor"],
    [data-testid="stDownloadButton"] button {
        border-radius: 10px;
        font-weight: 600;
        transition: border-color .15s ease, background-color .15s ease;
    }
    div.stButton > button[kind="primary"],
    [data-testid="stDownloadButton"] button {
        background: var(--teal);
        border-color: var(--teal);
        color: var(--navy);
    }
    div.stButton > button[kind="primary"]:hover,
    [data-testid="stDownloadButton"] button:hover {
        background: #0D9488;
        border-color: var(--gold);
        color: var(--navy);
    }
    a[data-testid="stPageLink-Anchor"] {
        background: var(--white);
        border: 1px solid rgba(212, 175, 55, .58);
        color: var(--navy);
    }
    a[data-testid="stPageLink-Anchor"] p {
        color: var(--navy);
    }
    a[data-testid="stPageLink-Anchor"]:hover {
        border-color: var(--teal);
        background: #fff;
    }
    .landing-grid {
        display: grid;
        grid-template-columns: repeat(3, minmax(0, 1fr));
        gap: 18px;
        margin: 12px 0 24px;
    }
    .landing-card {
        display: flex;
        min-height: 150px;
        flex-direction: column;
        gap: 10px;
        padding: 22px;
        border: 1px solid rgba(212, 175, 55, .72);
        border-top: 3px solid var(--gold);
        border-radius: 14px;
        background: var(--white);
        box-shadow: 0 12px 28px rgba(0, 0, 0, .16);
        color: var(--navy) !important;
        text-decoration: none !important;
        transition: transform .16s ease, box-shadow .16s ease, border-color .16s ease;
    }
    .landing-card:hover {
        transform: translateY(-3px);
        border-color: var(--teal);
        box-shadow: 0 16px 32px rgba(0, 0, 0, .22);
    }
    .landing-card-number {
        color: #0f766e;
        font-size: .78rem;
        font-weight: 750;
        letter-spacing: .12em;
    }
    .landing-card-title { color: var(--navy); font-size: 1.1rem; font-weight: 700; }
    .landing-card-description { color: #475569; font-size: .92rem; line-height: 1.55; }
    .premium-panel {
        padding: 18px 20px;
        border: 1px solid rgba(212, 175, 55, .4);
        border-left: 3px solid var(--gold);
        border-radius: 12px;
        background: rgba(28, 61, 112, .48);
    }
    [data-testid="stFileUploaderDropzone"] {
        background: var(--white);
        border: 1px dashed var(--teal);
        border-radius: 14px;
    }
    [data-testid="stFileUploaderDropzone"] * { color: var(--navy); }
    [data-testid="stFileUploaderDropzone"] button {
        background: var(--teal) !important;
        border-color: var(--teal) !important;
        color: var(--navy) !important;
    }
    [data-testid="stFileUploaderDropzone"] button * {
        color: var(--navy) !important;
        fill: var(--navy) !important;
    }
    [data-testid="stAlert"],
    [data-testid="stExpander"],
    [data-testid="stTabs"] [role="tablist"] {
        border-radius: 12px;
    }
    [data-testid="stExpander"] {
        background: var(--white);
        border: 1px solid rgba(212, 175, 55, .36);
        color: var(--navy);
    }
    [data-testid="stExpander"] p,
    [data-testid="stExpander"] h1,
    [data-testid="stExpander"] h2,
    [data-testid="stExpander"] h3 { color: var(--navy); }
    [data-testid="stDataFrame"] {
        border: 1px solid rgba(212, 175, 55, .36);
        border-radius: 12px;
        overflow: hidden;
    }
    [data-testid="stChatInput"] {
        border-color: var(--teal);
        border-radius: 14px;
    }
    input, textarea, [data-baseweb="select"] > div {
        border-radius: 9px !important;
    }
    [data-testid="stChatMessage"] {
        border: 1px solid var(--line);
        border-radius: 14px;
        background: rgba(28, 61, 112, .36);
    }
    @media (max-width: 700px) {
        .main .block-container { padding-top: 1.25rem; }
        .landing-grid { grid-template-columns: 1fr; }
    }
    </style>
    """,
    unsafe_allow_html=True,
)

analysis_page = st.Page(
    "pages/2_Report_Analysis.py",
    title="Report Analysis",
    icon="📄",
    url_path="report-analysis",
)
chatbot_page = st.Page(
    "pages/3_AI_Chatbot.py",
    title="AI Chatbot",
    icon="💬",
    url_path="ai-chatbot",
)
history_page = st.Page(
    "pages/4_Report_History.py",
    title="Report History",
    icon="🗂️",
    url_path="report-history",
)
about_page = st.Page(
    "pages/5_About.py",
    title="About",
    icon="ℹ️",
    url_path="about",
)


def show_landing_page():
    st.title("Understand your medical report")
    st.write(
        "Upload a PDF or image to extract laboratory values and receive a "
        "plain-language educational explanation."
    )

    st.header("Get started")
    st.markdown(
        """
        <div class="landing-grid">
          <a class="landing-card" href="/report-analysis">
            <span class="landing-card-number">01 / ANALYZE</span>
            <span class="landing-card-title">Report Analysis</span>
            <span class="landing-card-description">Upload a report and review its extracted values.</span>
          </a>
          <a class="landing-card" href="/ai-chatbot">
            <span class="landing-card-number">02 / ASK</span>
            <span class="landing-card-title">AI Chatbot</span>
            <span class="landing-card-description">Ask questions about your selected report.</span>
          </a>
          <a class="landing-card" href="/report-history">
            <span class="landing-card-number">03 / REVIEW</span>
            <span class="landing-card-title">Report History</span>
            <span class="landing-card-description">Reopen or delete previously analyzed reports.</span>
          </a>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.divider()
    st.header("How it works")
    st.markdown(
        """
        1. Upload a PDF, JPG, or PNG report.
        2. The app extracts text and identifies test results.
        3. Review the explanation and ask questions.
        4. Download a PDF summary or view the report later.
        """
    )
    st.markdown(
        '<div class="premium-panel"><b>Medical disclaimer:</b> This application provides '
        'educational information only. It does not diagnose conditions or prescribe '
        'treatment. Consult a qualified healthcare professional for medical decisions.</div>',
        unsafe_allow_html=True,
    )


home_page = st.Page(
    show_landing_page,
    title="Home",
    icon="🏠",
    url_path="home",
    default=True,
)

with st.sidebar:
    st.title(APP_NAME)
    st.caption("Medical report analysis and health education")

selected_page = st.navigation(
    [home_page, analysis_page, chatbot_page, history_page, about_page],
    position="sidebar",
)
selected_page.run()

