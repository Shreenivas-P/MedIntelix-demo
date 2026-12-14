from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


OUTPUT = Path(__file__).resolve().parent / "MediExplain_AI_Groq_API_Viva_Guide.pdf"


def P(text, style):
    return Paragraph(text, style)


styles = getSampleStyleSheet()
styles.add(ParagraphStyle(
    name="CoverTitle",
    parent=styles["Title"],
    fontName="Helvetica-Bold",
    fontSize=26,
    leading=32,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#183B56"),
    spaceAfter=18,
))
styles.add(ParagraphStyle(
    name="CoverSub",
    parent=styles["Normal"],
    fontSize=12,
    leading=18,
    alignment=TA_CENTER,
    textColor=colors.HexColor("#4F6470"),
))
styles.add(ParagraphStyle(
    name="Section",
    parent=styles["Heading1"],
    fontName="Helvetica-Bold",
    fontSize=16,
    leading=20,
    textColor=colors.HexColor("#247DA0"),
    spaceBefore=14,
    spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="SubSection",
    parent=styles["Heading2"],
    fontName="Helvetica-Bold",
    fontSize=12,
    leading=16,
    textColor=colors.HexColor("#183B56"),
    spaceBefore=10,
    spaceAfter=5,
))
styles.add(ParagraphStyle(
    name="QA",
    parent=styles["Normal"],
    fontName="Helvetica",
    fontSize=9.5,
    leading=14,
    leftIndent=10,
    rightIndent=10,
    borderPadding=7,
    backColor=colors.HexColor("#F3F8FA"),
    borderColor=colors.HexColor("#D4E5EC"),
    borderWidth=0.5,
    borderRadius=4,
    spaceBefore=4,
    spaceAfter=8,
))
styles.add(ParagraphStyle(
    name="CodeBlock",
    parent=styles["Normal"],
    fontName="Courier",
    fontSize=8.5,
    leading=12,
    leftIndent=14,
    rightIndent=14,
    borderPadding=8,
    backColor=colors.HexColor("#EEF3F5"),
    borderColor=colors.HexColor("#CAD8DE"),
    borderWidth=0.5,
))


def header_footer(canvas, doc):
    canvas.saveState()
    canvas.setFillColor(colors.HexColor("#183B56"))
    canvas.setFont("Helvetica-Bold", 8)
    canvas.drawString(0.55 * inch, 0.35 * inch, "MediExplain AI - Groq API and Viva Guide")
    canvas.setFillColor(colors.HexColor("#66808C"))
    canvas.setFont("Helvetica", 8)
    canvas.drawRightString(A4[0] - 0.55 * inch, 0.35 * inch, f"Page {doc.page}")
    canvas.restoreState()


story = []

story += [
    Spacer(1, 1.2 * inch),
    P("MediExplain AI", styles["CoverTitle"]),
    P("Groq API, Project Architecture, Viva Questions and Job Interview Answers", styles["CoverSub"]),
    Spacer(1, 0.35 * inch),
    HRFlowable(width="70%", thickness=1.5, color=colors.HexColor("#78B4C7"), hAlign="CENTER"),
    Spacer(1, 0.3 * inch),
    P("Complete Study and Presentation Guide", styles["CoverSub"]),
    Spacer(1, 1.2 * inch),
    P("Educational and informational project documentation", styles["CoverSub"]),
    PageBreak(),
]

story += [
    P("1. What this project does", styles["Section"]),
    P(
        "MediExplain AI is an educational Streamlit application that accepts medical reports in "
        "PDF, JPG, JPEG, or PNG format. It extracts text using PyMuPDF or Tesseract OCR, cleans "
        "the text, identifies structured laboratory values, sends relevant context to Groq-hosted "
        "Llama models, presents a plain-language explanation, saves report history in SQLite, "
        "supports a report-aware chatbot, and generates a downloadable PDF summary.",
        styles["Normal"],
    ),
    P(
        "<b>Important:</b> The project does not diagnose diseases, prescribe medicine, or replace "
        "a qualified healthcare professional.",
        styles["QA"],
    ),
]

story += [
    P("2. How the Groq API key works", styles["Section"]),
    P("Step 1: Store the key outside source code", styles["SubSection"]),
    P(
        "The key is stored in the root <b>.env</b> file. The file should contain configuration "
        "similar to:",
        styles["Normal"],
    ),
    P("GROQ_API_KEY=your_secret_key<br/>GROQ_MODEL=llama-3.3-70b-versatile<br/>"
      "BEYOND_PRESENCE_API_KEY=<br/>MAX_UPLOAD_SIZE_MB=20", styles["CodeBlock"]),
    P(
        "Never place the real key in Python source code, screenshots, README files, Git commits, "
        "chat logs, report PDFs, or browser JavaScript.",
        styles["QA"],
    ),
]

story += [
    P("Step 2: Load the key", styles["SubSection"]),
    P(
        "config.py loads the file using python-dotenv and reads values with os.getenv(). "
        "GROQ_API_KEY becomes the application credential. GROQ_MODEL identifies the supported "
        "Llama model. The key is kept in server-side Python memory.",
        styles["Normal"],
    ),
    P(
        "GROQ_API_KEY = os.getenv(&quot;GROQ_API_KEY&quot;, &quot;&quot;)<br/>"
        "GROQ_MODEL = os.getenv(&quot;GROQ_MODEL&quot;, &quot;llama-3.3-70b-versatile&quot;)",
        styles["CodeBlock"],
    ),
]

story += [
    P("Step 3: Check configuration", styles["SubSection"]),
    P(
        "GroqClient receives the key and model. is_configured() confirms that the key is not empty. "
        "If it is missing, the application raises GroqUnavailableError rather than calling Groq.",
        styles["Normal"],
    ),
    P(
        "if not self.is_configured():<br/>"
        "&nbsp;&nbsp;raise GroqUnavailableError(&quot;GROQ_API_KEY is not configured&quot;)",
        styles["CodeBlock"],
    ),
]

story += [
    P("Step 4: Send an authorized HTTPS request", styles["SubSection"]),
    P(
        "The Groq Python SDK creates a client with the key and sends a chat-completion request "
        "to Groq. The request contains role-based messages, the prompt, model name, temperature, "
        "and maximum response length.",
        styles["Normal"],
    ),
    P(
        "Your computer → Groq SDK → HTTPS request + API key → Groq servers → "
        "Selected Llama model → Generated text → Your Python application → Streamlit",
        styles["QA"],
    ),
    P(
        "The original uploaded file is not uploaded directly by this implementation. The application "
        "reads the file locally, extracts text, and sends the selected report context to Groq.",
        styles["Normal"],
    ),
]

story += [
    P("Step 5: Control model behavior", styles["SubSection"]),
    P(
        "The key authorizes access, but prompt engineering controls the requested behavior. "
        "The prompts require simple explanations, use of supplied information, uncertainty, "
        "professional consultation, and no diagnosis or medicine prescription.",
        styles["Normal"],
    ),
]

story += [
    P("Step 6: Handle response and failures", styles["SubSection"]),
    P(
        "GroqClient handles missing keys, invalid credentials, unsupported models, network failures, "
        "rate limits, and general API errors. Report analysis and chatbot modules display useful "
        "fallback information rather than silently failing.",
        styles["Normal"],
    ),
]

story += [
    P("3. Complete application workflow", styles["Section"]),
]
workflow = [
    ["Step", "Work performed"],
    ["1", "User opens Streamlit app.py"],
    ["2", "User uploads PDF, JPG, JPEG, or PNG"],
    ["3", "file_validator checks extension and size"],
    ["4", "PDF reader or image/OCR reader extracts text"],
    ["5", "text_cleaner removes unwanted formatting"],
    ["6", "medical_extraction finds structured values"],
    ["7", "GroqClient sends report context and prompt"],
    ["8", "Groq Llama model creates an explanation"],
    ["9", "SQLite database saves report and values"],
    ["10", "Chatbot uses the selected report context"],
    ["11", "ReportLab creates a downloadable PDF"],
]
t = Table(workflow, colWidths=[0.55 * inch, 5.8 * inch], repeatRows=1)
t.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#247DA0")),
    ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
    ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#AFC6CF")),
    ("FONTNAME", (0, 1), (0, -1), "Helvetica-Bold"),
    ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F5F9FB")]),
]))
story.append(t)

story += [
    P("4. File architecture", styles["Section"]),
    P(
        "<b>app.py</b> - Main entry point and application setup.<br/>"
        "<b>config.py</b> - Environment variables and application configuration.<br/>"
        "<b>requirements.txt</b> - Required Python dependencies.<br/>"
        "<b>.env</b> - Local secret credentials and model configuration.<br/>"
        "<b>.gitignore</b> - Excludes secrets and generated or temporary files.",
        styles["Normal"],
    ),
    P(
        "<b>pages/1_Home.py</b> - Introduction and workflow.<br/>"
        "<b>pages/2_Report_Analysis.py</b> - Upload, extraction, analysis and PDF download.<br/>"
        "<b>pages/3_AI_Chatbot.py</b> - Report-specific conversation.<br/>"
        "<b>pages/4_Report_History.py</b> - Saved records and comparison.<br/>"
        "<b>pages/5_About.py</b> - Project and technology information.",
        styles["Normal"],
    ),
    P(
        "<b>pdf_reader.py</b> - Selectable PDF text extraction.<br/>"
        "<b>image_reader.py</b> - Image validation and loading.<br/>"
        "<b>ocr_processor.py</b> - Tesseract OCR and preprocessing.<br/>"
        "<b>text_cleaner.py</b> - Whitespace and formatting cleanup.<br/>"
        "<b>medical_extraction.py</b> - Structured values and deterministic parsing.<br/>"
        "<b>groq_client.py</b> - Groq authentication and chat-completion API calls.",
        styles["Normal"],
    ),
    P(
        "<b>report_analysis.py</b> - AI report summary and observations.<br/>"
        "<b>chatbot.py</b> - Context-aware follow-up answers.<br/>"
        "<b>report_generator.py</b> - Downloadable ReportLab PDF.<br/>"
        "<b>safety_validator.py</b> - Medical disclaimers and safe fallback text.",
        styles["Normal"],
    ),
    P(
        "<b>database/db.py</b> - SQLite initialization, saving, retrieval and deletion.<br/>"
        "<b>database/models.py</b> - Pydantic structures for reports and values.<br/>"
        "<b>prompts/</b> - Separate analysis, extraction and chatbot instructions.<br/>"
        "<b>utils/</b> - File validation, session state and helper functions.",
        styles["Normal"],
    ),
]

questions = [
    ("What is MediExplain AI?",
     "MediExplain AI is an educational medical-report analysis application. It accepts PDF or image reports, extracts text, identifies laboratory values, generates Groq-powered explanations, maintains report history, supports a contextual chatbot, and creates downloadable PDF summaries."),
    ("What problem does it solve?",
     "It makes laboratory terminology and report values easier to understand. It also lets users ask report-related follow-up questions, while clearly stating limitations and recommending professional interpretation."),
    ("Why did you use Streamlit?",
     "Streamlit is a Python-native framework for rapidly building interactive web applications. It supports file uploads, tables, text areas, chat interfaces, previews and downloads."),
    ("Why did you use Groq?",
     "Groq provides API access to hosted Llama language models. The SDK makes authentication and chat-completion requests easier, while keeping model selection configurable."),
    ("Is Groq an AI model?",
     "No. Groq is the provider and API infrastructure. Llama is the language-model family selected through Groq."),
    ("What is an API key?",
     "An API key is a secret credential that identifies and authorizes the application or account making a request. It should be protected like a password."),
    ("How is the key loaded?",
     "config.py loads .env using python-dotenv. os.getenv() reads GROQ_API_KEY and GROQ_MODEL into Python variables."),
    ("How is the key kept secure?",
     "It is not hardcoded in source code, is excluded by .gitignore, is used only by server-side Python, and should be placed in Streamlit Secrets when deployed."),
    ("What happens if the key is missing?",
     "GroqClient.is_configured() returns false. The application raises GroqUnavailableError and displays a helpful fallback instead of making an unauthorized API call."),
    ("What happens if the key is invalid?",
     "Groq rejects authentication. GroqClient converts the SDK exception into a readable GroqUnavailableError."),
    ("What happens if Groq reaches a rate limit?",
     "GroqClient identifies the rate-limit error and asks the user to wait and try again. It does not continue pretending that a successful response occurred."),
    ("What is an environment variable?",
     "It is a key-value setting stored outside source code. It makes credentials and configuration adjustable without editing individual modules."),
    ("What is the difference between .env and Streamlit Secrets?",
     ".env is convenient for local development. Streamlit Secrets is deployment-managed configuration that keeps secrets outside the repository."),
    ("What should you do if a key is exposed?",
     "Immediately revoke it and create a replacement, remove the exposed credential from source and Git history, review repository access, and update the secure deployment configuration."),
    ("What is a chat completion?",
     "It is an API operation that sends role-based messages to a language model and receives a generated response."),
    ("What are system and user messages?",
     "A system message defines behavior or constraints. A user message contains the actual task or question."),
    ("What is temperature?",
     "Temperature controls response randomness. Lower values are more predictable and conservative; higher values are more varied."),
    ("What is max_tokens?",
     "It limits the maximum number of generated output tokens in a model response."),
    ("What is a token?",
     "A token is a unit of text processed by a language model. It may represent part of a word or a short complete word."),
    ("What is prompt engineering?",
     "It is the process of clearly defining task information, output format, constraints and uncertainty handling in prompts."),
    ("Why are separate prompts used?",
     "Analysis, extraction and chatbot tasks have different objectives. Separate prompts make behavior easier to maintain and test."),
    ("Can prompt engineering guarantee medical safety?",
     "No. Prompts reduce unsafe behavior but do not guarantee correctness. Output must include uncertainty and a professional-consultation disclaimer."),
    ("How are PDF reports processed?",
     "PyMuPDF reads selectable text page by page. If the PDF contains no selectable text, pages are rendered as images and passed to OCR."),
    ("What is OCR?",
     "Optical Character Recognition converts visible characters in an image into machine-readable text."),
    ("What is Tesseract OCR?",
     "Tesseract is an open-source OCR engine that recognizes characters and words in an image."),
    ("Why are images preprocessed?",
     "Filtering reduces noise, contrast makes text more distinguishable, and sharpening improves character edges."),
    ("What image formats are supported?",
     "PDF, JPG, JPEG and PNG."),
    ("What happens if OCR fails?",
     "The application raises a clear error or no-text condition rather than inventing report content."),
    ("What are OCR limitations?",
     "OCR can misread handwriting, unusual fonts, low-resolution images, dense tables and medical abbreviations."),
    ("What is text cleaning?",
     "It standardizes line breaks and whitespace while preserving medical values and units."),
    ("How are medical values extracted?",
     "The project first uses deterministic regular-expression parsing. Groq may help with difficult or variable layouts."),
    ("What is deterministic parsing?",
     "It follows fixed rules and produces the same result for the same input, unlike probabilistic AI generation."),
    ("How are abnormal values identified?",
     "A numeric result is compared with the supplied lower and upper laboratory reference range."),
    ("Why should reference ranges not be replaced with population averages?",
     "Laboratory ranges vary by laboratory, units, patient group, age, sex, method and other factors."),
    ("How does the project avoid inventing values?",
     "The prompts prohibit invented values. Missing or null values remain missing rather than being inferred."),
    ("Can the application diagnose disease?",
     "No. It has insufficient clinical context and must not present report interpretation as a diagnosis."),
    ("Can it prescribe medicine?",
     "No. The prompts and interface require professional consultation for medical decisions."),
    ("What is Pydantic used for?",
     "Pydantic validates data structures and type fields for reports and medical values."),
    ("Which database is used?",
     "SQLite, a lightweight serverless database suitable for local development and prototypes."),
    ("Which tables are created?",
     "Users, reports, medical_values and chat_history."),
    ("How is report history saved?",
     "db.py inserts the filename, upload date, extracted text and analysis summary, plus structured values."),
    ("How is deletion implemented?",
     "The application deletes the report's chat history and medical values, then deletes the report record."),
    ("What are foreign keys?",
     "They connect records across tables. For example, a chat message or medical value belongs to a report."),
    ("What is SQL injection?",
     "It is an attack in which untrusted input changes SQL behavior. Parameterized ? placeholders prevent direct unsafe interpolation."),
    ("How does session_state work?",
     "Streamlit session_state stores temporary values in the current browser session, including extracted text and chat history."),
    ("How does the chatbot use report context?",
     "It sends the selected report text, conversation history and the user's question to Groq, while also warning that missing information is unavailable."),
    ("How is a PDF generated?",
     "ReportLab creates a PDF from the analysis, structured values and disclaimer. Streamlit download_button sends it to the browser."),
    ("How can report comparison work?",
     "Users select two reports, and the history page combines their stored structured values for side-by-side review."),
    ("What is FastAPI in this project?",
     "FastAPI is an optional future backend. It provides API routes for chat, report retrieval, history and deletion."),
    ("How is the project deployed?",
     "It runs locally with streamlit run app.py and can be deployed on Streamlit Cloud with secrets and GitHub source."),
    ("What are production security requirements?",
     "Authentication, authorization, encryption, secure deletion, retention policies, audit logs, secure backups and upload scanning."),
    ("How would you test Groq integration?",
     "Test missing and invalid keys, unsupported models, rate limits, network failures, malformed JSON, empty responses and valid responses."),
    ("How do you test the project?",
     "Use unit tests for deterministic functions, integration tests for PDF and database operations, mocked AI tests and UI tests."),
    ("How do you reduce hallucinations?",
     "Use supplied context only, deterministic validation, JSON schemas, uncertainty labels, source reporting and strict prompts."),
    ("What is prompt injection?",
     "It occurs when report text or a user tries to change model behavior rather than just provide untrusted data."),
    ("What is retrieval?",
     "Retrieval selects relevant source text and supplies it to the model. In this project, report context serves that role."),
    ("What is a large language model?",
     "It is a probabilistic text model trained on large datasets. It predicts text patterns but does not inherently verify facts."),
    ("What would you improve first?",
     "Authentication and encryption, stronger table-aware extraction, OCR confidence, schema validation, integration tests and better production data retention."),
]

story += [P("5. Viva questions and answers", styles["Section"])]
for question, answer in questions:
    story.append(P(f"<b>Question:</b> {question}", styles["SubSection"]))
    story.append(P(f"<b>Answer:</b> {answer}", styles["QA"]))

story += [
    PageBreak(),
    P("6. Job interview answers", styles["Section"]),
    P("Explain the project in one minute", styles["SubSection"]),
    P(
        "<b>Suggested answer:</b> I built MediExplain AI as a modular Streamlit application that "
        "allows users to upload laboratory reports as PDF or images. It extracts text using "
        "PyMuPDF or Tesseract OCR, identifies structured values with deterministic parsing and "
        "optional Groq extraction, and generates simplified educational explanations. It includes "
        "a context-aware chatbot, SQLite history, report comparison, PDF downloads and clear "
        "medical disclaimers. Credentials remain outside source code and all AI features include "
        "fallback and error handling.",
        styles["QA"],
    ),
    P("What was your biggest challenge?", styles["SubSection"]),
    P(
        "<b>Suggested answer:</b> Medical reports use inconsistent layouts, units and OCR quality. "
        "I separated deterministic parsing from probabilistic AI extraction, kept missing values "
        "as missing, and added fallback behavior for OCR and Groq failures.",
        styles["QA"],
    ),
    P("How does data flow through the application?", styles["SubSection"]),
    P(
        "<b>Suggested answer:</b> Upload -> file validation -> PDF extraction or image OCR -> "
        "text cleaning -> structured extraction -> Groq analysis or fallback -> SQLite storage -> "
        "chatbot context -> ReportLab PDF generation.",
        styles["QA"],
    ),
    P("Why use SQLite instead of PostgreSQL?", styles["SubSection"]),
    P(
        "<b>Suggested answer:</b> SQLite is appropriate for the first local prototype because it "
        "requires little setup and no separate server. PostgreSQL would be preferable for a hosted "
        "multi-user system requiring concurrency, authentication, backups and scaling.",
        styles["QA"],
    ),
    P("How would you improve the project?", styles["SubSection"]),
    P(
        "<b>Suggested answer:</b> I would add authentication, encrypted storage, key rotation, "
        "table-aware extraction, OCR confidence scores, semantic search, multilingual support, "
        "comprehensive integration tests, asynchronous processing and monitoring.",
        styles["QA"],
    ),
]

story += [
    P("7. Project and security checklist", styles["Section"]),
]
checklist = [
    "The real Groq key is inside .env, not in source code.",
    ".env is excluded by .gitignore.",
    "The key is not visible in screenshots or logs.",
    "Streamlit Secrets or deployment secrets are used for the deployed app.",
    "The key is revoked if accidentally exposed.",
    "Generated PDFs and the database do not contain the API key.",
    "Missing-key, invalid-key and rate-limit behavior has been tested.",
    "Report text is not logged or printed during normal operation.",
    "File type and size are validated.",
    "The interface includes a medical disclaimer.",
    "The chatbot says when report information is unavailable.",
    "No model output is presented as a diagnosis or prescription.",
]
story.append(Table(
    [["", item] for item in checklist],
    colWidths=[0.35 * inch, 6.0 * inch],
    style=TableStyle([
        ("BACKGROUND", (0, 0), (-1, -1), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#D4E2E7")),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("ROWBACKGROUNDS", (0, 0), (-1, -1), [colors.white, colors.HexColor("#F7FAFB")]),
    ]),
))

story += [
    Spacer(1, 14),
    P("8. Medical safety conclusion", styles["Section"]),
    P(
        "MediExplain AI is an educational report-understanding application, not a diagnosis or "
        "medical-treatment system. Laboratory values require interpretation by qualified "
        "professionals, especially where symptoms, history or complex findings are involved.",
        styles["QA"],
    ),
]

doc = SimpleDocTemplate(
    str(OUTPUT),
    pagesize=A4,
    rightMargin=0.55 * inch,
    leftMargin=0.55 * inch,
    topMargin=0.55 * inch,
    bottomMargin=0.55 * inch,
    title="MediExplain AI - Groq API and Viva Guide",
    author="MediExplain AI",
)
doc.build(story, onFirstPage=header_footer, onLaterPages=header_footer)
print(OUTPUT)
