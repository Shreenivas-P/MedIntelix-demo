# PRODUCT REQUIREMENTS DOCUMENT

# MediExplain AI
### AI-Powered Medical Report Analyzer and Conversational Health Assistant

**Project Type:** AI / Generative AI / NLP / Web Application

**Primary Language:** Python

**Frontend:** Streamlit

**LLM Provider:** Groq API

**AI Model:** Configurable Groq-supported Llama model

**Deployment:** GitHub + Streamlit Cloud

---

# 1. PROJECT OVERVIEW

MediExplain AI is an intelligent medical document understanding application designed to help users understand their laboratory reports using Artificial Intelligence.

Users can upload medical reports in PDF or image formats. The system extracts text using Python-based PDF processing and OCR technologies.

The extracted information is processed using Groq LLM to generate simplified medical explanations, identify values outside the laboratory's supplied reference ranges, and produce an understandable report summary.

The application also provides an interactive AI chatbot that allows users to ask questions about their uploaded medical reports.

The system may include an optional AI video assistant using Beyond Presence to provide a more interactive experience.

The application is intended for educational and informational purposes and does not replace professional medical advice.

# 2. PROJECT OBJECTIVES

1. Develop an AI-powered medical report analyzer.
2. Extract information from PDF and image-based medical reports.
3. Integrate Groq LLM for intelligent report understanding.
4. Implement OCR-based document processing.
5. Identify medical test names, values, units and reference ranges.
6. Generate simplified medical explanations.
7. Develop a context-aware AI chatbot.
8. Generate downloadable PDF summaries.
9. Store report history using SQLite.
10. Deploy the application using Streamlit Cloud.

# 3. TECHNOLOGY STACK

| Technology | Purpose |
|---|---|
| Python | Core development |
| Streamlit | Frontend and dashboard |
| Groq API | LLM integration |
| Llama | Medical report explanation |
| PyMuPDF | PDF text extraction |
| Tesseract OCR | Image and scanned PDF extraction |
| Pillow | Image processing |
| Pandas | Data processing |
| SQLite | Database |
| Pydantic | Data validation |
| ReportLab | PDF generation |
| Requests | External API communication |
| FastAPI | Optional backend API |
| Beyond Presence | Optional video assistant |
| Git | Version control |
| GitHub | Source code hosting |
| Streamlit Cloud | Application deployment |

# 4. COMPLETE PROJECT FOLDER STRUCTURE

Create the following project folder in VS Code.

MediExplain_AI/

    |
    |-- app.py
    |-- config.py
    |-- requirements.txt
    |-- .env
    |-- .gitignore
    |-- README.md
    |
    |-- pages/
    |     |-- 1_Home.py
    |     |-- 2_Report_Analysis.py
    |     |-- 3_AI_Chatbot.py
    |     |-- 4_Report_History.py
    |     |-- 5_About.py
    |
    |-- modules/
    |     |-- pdf_reader.py
    |     |-- image_reader.py
    |     |-- ocr_processor.py
    |     |-- text_cleaner.py
    |     |-- medical_extraction.py
    |     |-- groq_client.py
    |     |-- report_analysis.py
    |     |-- chatbot.py
    |     |-- report_generator.py
    |     |-- safety_validator.py
    |
    |-- database/
    |     |-- db.py
    |     |-- models.py
    |
    |-- prompts/
    |     |-- analysis_prompt.py
    |     |-- chatbot_prompt.py
    |     |-- extraction_prompt.py
    |
    |-- utils/
    |     |-- file_validator.py
    |     |-- helpers.py
    |     |-- session_manager.py
    |
    |-- assets/
    |     |-- logo.png
    |     |-- background.png
    |
    |-- generated_reports/
    |
    |-- tests/
          |-- test_pdf_reader.py
          |-- test_ocr.py
          |-- test_extraction.py
          |-- test_groq.py

    |
    |-- api/                  (FUTURE MODULE)
          |-- main.py
          |-- routes.py
          |-- schemas.py

# 5. FILE-BY-FILE RESPONSIBILITIES

## A. Main Application

### app.py

This is the main entry point.

Responsibilities:

- Initialize Streamlit.
- Configure application layout.
- Load configuration.
- Initialize session state.
- Display navigation.
- Load application pages.
- Handle application-level errors.

The application should start using:

streamlit run app.py

### config.py

Responsibilities:

- Load environment variables.
- Configure Groq API.
- Store model configuration.
- Define upload size limits.
- Configure application settings.

Never hardcode API keys.

### requirements.txt

Contains all Python dependencies required to run the project.

### .env

Stores secret credentials.

Example:

GROQ_API_KEY=your_groq_api_key
GROQ_MODEL=your_supported_model_id

Optional future credentials:

BEYOND_PRESENCE_API_KEY=your_api_key

Do not upload this file to GitHub.

### .gitignore

Exclude:

- .env
- __pycache__/
- .venv/
- generated_reports/
- *.db
- temporary uploaded documents

---

# 6. FRONTEND MODULES

Use Streamlit to create a clean, modern web application.

## Page 1: Home

File: pages/1_Home.py

Features:

- Application logo.
- Project introduction.
- Welcome section.
- How the application works.
- Upload report button.
- Features overview.
- Medical safety disclaimer.

## Page 2: Report Analysis

File: pages/2_Report_Analysis.py

Features:

- Upload PDF.
- Upload JPG.
- Upload PNG.
- Display document preview.
- Analyse Report button.
- Display extraction status.
- Display AI-generated analysis.
- Display structured medical values.
- Highlight observations.

## Page 3: AI Chatbot

File: pages/3_AI_Chatbot.py

Features:

- Interactive chat interface.
- User message input.
- AI-generated responses.
- Conversation history.
- Follow-up questions.
- Context from the uploaded medical report.

The chatbot must answer using the selected report context and clearly indicate when information is unavailable.

## Page 4: Report History

File: pages/4_Report_History.py

Features:

- Display previously analysed reports.
- Show analysis date.
- View previous summaries.
- Delete stored report records.
- Compare previous reports when supported.

## Page 5: About

File: pages/5_About.py

Features:

- Project information.
- Technology stack.
- Application workflow.
- Developer information.
- Medical disclaimer.

---

# 7. DOCUMENT PROCESSING MODULES

## pdf_reader.py

Purpose: Extract text from PDF documents.

Responsibilities:

- Read uploaded PDF files.
- Extract selectable text using PyMuPDF.
- Process multiple pages.
- Detect empty extraction results.
- Pass scanned documents to OCR processing.

## image_reader.py

Purpose: Process uploaded medical report images.

Responsibilities:

- Open JPG and PNG files.
- Validate image formats.
- Prepare images for OCR.
- Handle image processing errors.

## ocr_processor.py

Purpose: Extract text from scanned medical documents.

Use Tesseract OCR.

Responsibilities:

- Convert scanned documents into readable images.
- Improve image quality.
- Perform OCR.
- Extract text.
- Handle OCR errors.

## text_cleaner.py

Purpose: Clean extracted document text.

Responsibilities:

- Remove unnecessary whitespace.
- Correct formatting issues where possible.
- Organize extracted text.
- Preserve medical values and units.
- Prepare text for AI processing.

---

# 8. MEDICAL INFORMATION EXTRACTION

File: modules/medical_extraction.py

This module identifies structured medical information from extracted text.

Required information:

1. Test name.
2. Test result.
3. Measurement unit.
4. Reference range.
5. Laboratory details.
6. Report date, when available.

Example:

Input:

Haemoglobin: 13.5 g/dL
Reference Range: 13–17 g/dL

Expected structured output:

{
    "test_name": "Haemoglobin",
    "result": 13.5,
    "unit": "g/dL",
    "reference_range": "13-17",
    "status": "Within supplied reference range"
}

Requirements:

- Use Python for deterministic parsing where possible.
- Use Groq for difficult or variable document layouts.
- Validate the returned structure.
- Preserve the original extracted values.
- Never invent missing medical values.

---

# 9. GROQ LLM INTEGRATION

File: modules/groq_client.py

Groq is the primary LLM provider.

Responsibilities:

- Initialize Groq client.
- Read API credentials.
- Configure the selected model.
- Send prompts.
- Receive model responses.
- Handle API errors.
- Handle rate limits.
- Return AI-generated content.

Use the official Groq Python SDK.

Package:

groq

Groq API will support:

1. Medical report explanations.
2. Medical terminology explanations.
3. Report summarization.
4. Structured information extraction.
5. Conversational chatbot responses.

The selected model must be configurable rather than hardcoded throughout the application.

## Prompt Engineering

Create separate prompt files.

analysis_prompt.py

Used to explain medical reports.

extraction_prompt.py

Used to extract structured medical information.

chatbot_prompt.py

Used to answer questions about uploaded reports.

Prompts must instruct the model to:

- Use only the supplied report information when discussing individual results.
- Never invent values or reference ranges.
- Explain medical terms in simple English.
- Communicate uncertainty.
- Never diagnose diseases.
- Never prescribe medicines.
- Recommend professional consultation for clinical decisions.

---

# 10. AI MEDICAL REPORT ANALYSIS

File: modules/report_analysis.py

This is the main intelligence module.

Workflow:

1. Receive extracted text.
2. Receive structured medical information.
3. Validate extracted values and ranges.
4. Send relevant information to Groq.
5. Receive AI-generated explanations.
6. Organize the results.
7. Return analysis to Streamlit.

Expected output:

### Medical Report Summary

A simplified overview of the uploaded document.

### Medical Observations

Identify results outside the supplied laboratory reference ranges.

### Medical Terminology

Explain technical medical terms in simple language.

### Important Information

Mention missing values, unclear extraction and information requiring professional interpretation.

### Overall Explanation

Generate a readable summary without declaring the user healthy or unhealthy.

---

# 11. AI CHATBOT

File: modules/chatbot.py

Develop an interactive chatbot using Groq.

Features:

- Understand questions about the uploaded report.
- Maintain conversation history.
- Provide contextual responses.
- Explain medical terminology.
- Answer follow-up questions.
- Avoid unrelated or unsupported conclusions.

Chatbot workflow:

User Question
      |
      v
Retrieve Selected Report Context
      |
      v
Build Conversation Prompt
      |
      v
Send Request to Groq API
      |
      v
Receive AI Response
      |
      v
Display Response in Streamlit

The chatbot should not pretend to know information that is missing from the uploaded report.

---

# 12. DATABASE MODULE

Use SQLite.

File: database/db.py

Responsibilities:

- Initialize database.
- Create tables.
- Save report metadata.
- Save extracted information.
- Save report summaries.
- Retrieve report history.
- Delete report records.

File: database/models.py

Define database data structures.

Suggested tables:

### Users

- user_id
- name
- email
- created_at

### Reports

- report_id
- user_id
- filename
- upload_date
- extracted_text
- analysis_summary

### Medical_Values

- value_id
- report_id
- test_name
- result
- unit
- reference_range
- status

### Chat_History

- chat_id
- report_id
- user_message
- ai_response
- created_at

Store sensitive medical information securely. Avoid retaining original documents unless necessary and explicitly supported by the privacy design.

---

# 13. PDF REPORT GENERATION

File: modules/report_generator.py

Use ReportLab.

Responsibilities:

- Generate downloadable PDF summaries.
- Include report overview.
- Include extracted medical information.
- Include AI-generated explanations.
- Include important observations.
- Include disclaimer.
- Provide a download button in Streamlit.

---

# 14. OPTIONAL BEYOND PRESENCE INTEGRATION

This is an advanced future feature.

Purpose:

Create an AI video assistant that communicates report explanations through an AI avatar.

Possible features:

- Introduce the uploaded report summary.
- Explain medical terminology.
- Present important observations.
- Provide an interactive video experience.

Integration requirements:

- Check Beyond Presence API availability and account access.
- Configure API credentials securely.
- Connect using the supported API.
- Send approved explanation text.
- Display the generated avatar experience.

This feature must remain optional. The core application must work without Beyond Presence.

---

# 15. API DEVELOPMENT

The initial version will use Groq API directly through Python.

Future version may include FastAPI.

Suggested endpoints:

POST /api/upload-report

POST /api/analyze-report

POST /api/chat

GET /api/report-history

GET /api/report/{report_id}

DELETE /api/report/{report_id}

FastAPI will separate backend services from the Streamlit frontend.

Do not introduce this additional backend until the initial Streamlit application works properly.

---

# 16. COMPLETE APPLICATION WORKFLOW

USER
 |
 v
STREAMLIT APPLICATION
 |
 v
UPLOAD MEDICAL REPORT
 |
 v
FILE VALIDATION
 |
 v
DOCUMENT PROCESSING
 |
 +----------------------+
 |                      |
 v                      v
PDF EXTRACTION       IMAGE OCR
 |                      |
 +----------------------+
 |
 v
TEXT CLEANING
 |
 v
MEDICAL INFORMATION EXTRACTION
 |
 v
DATA VALIDATION
 |
 v
GROQ LLM
 |
 +---------------------------+
 |                           |
 v                           v
REPORT ANALYSIS          AI CHATBOT
 |                           |
 +---------------------------+
 |
 v
RESULTS DASHBOARD
 |
 v
SAVE REPORT HISTORY
 |
 v
GENERATE PDF
 |
 v
DOWNLOAD REPORT

FUTURE:
OPTIONAL BEYOND PRESENCE VIDEO ASSISTANT

---

# 17. DEVELOPMENT ROADMAP

Follow this exact development sequence.

### PHASE 1 – Environment Setup

- Create project folder.
- Open project in VS Code.
- Create Python virtual environment.
- Install dependencies.
- Create requirements.txt.
- Create .env.
- Configure Groq API key.

### PHASE 2 – Frontend Development

- Create app.py.
- Create Streamlit navigation.
- Develop Home page.
- Develop Report Analysis page.
- Develop Chatbot page.
- Develop History page.
- Create application styling.

### PHASE 3 – Document Processing

- Implement PDF extraction.
- Implement image processing.
- Integrate Tesseract OCR.
- Implement text cleaning.
- Test with sample documents.

### PHASE 4 – Medical Information Extraction

- Identify medical test names.
- Extract numerical values.
- Extract measurement units.
- Extract reference ranges.
- Validate extracted information.

### PHASE 5 – Groq LLM Integration

- Configure Groq SDK.
- Connect selected Llama model.
- Create prompt templates.
- Implement report explanation.
- Implement structured AI responses.
- Handle API errors.

### PHASE 6 – AI Chatbot

- Create chatbot interface.
- Integrate Groq.
- Add report context.
- Maintain conversation history.
- Test follow-up questions.

### PHASE 7 – Database

- Configure SQLite.
- Create database tables.
- Save report history.
- Retrieve previous reports.
- Implement deletion.

### PHASE 8 – PDF Generation

- Create PDF templates.
- Include extracted information.
- Include AI explanations.
- Add downloadable PDF functionality.

### PHASE 9 – Advanced Features

- Compare two reports.
- Add Kannada and English explanations.
- Improve chatbot responses.
- Integrate Beyond Presence if supported.
- Introduce FastAPI if required.

### PHASE 10 – Testing and Deployment

- Test PDF extraction.
- Test OCR.
- Test Groq API.
- Test chatbot.
- Test database.
- Test error handling.
- Upload code to GitHub.
- Configure Streamlit Cloud.
- Deploy the application.

---

# 18. TESTING REQUIREMENTS

Test the application using:

1. Digital PDF reports.
2. Scanned PDF reports.
3. JPG medical reports.
4. PNG medical reports.
5. Poor-quality images.
6. Documents with missing reference ranges.
7. Documents with multiple pages.
8. Invalid file formats.
9. Empty documents.
10. Groq API failures.

Verify that the application does not invent missing information or silently misinterpret extracted values.

---

# 19. SECURITY REQUIREMENTS

- Store API keys in environment variables.
- Never expose Groq API credentials.
- Exclude .env from GitHub.
- Validate uploaded files.
- Limit upload sizes.
- Protect stored medical information.
- Avoid logging sensitive report contents.
- Implement appropriate access controls.
- Clearly explain data retention and deletion policies.

---

# 20. FUTURE ENHANCEMENTS

After completing the main project:

1. AI video assistant.
2. Kannada and multilingual support.
3. Voice-based chatbot.
4. Comparison of multiple medical reports.
5. Advanced medical document extraction.
6. User authentication.
7. Cloud database.
8. FastAPI backend.
9. Advanced document understanding.
10. More detailed report visualizations.

---

# 21. EXPECTED FINAL DELIVERABLE

The completed project should provide:

- Fully functional Streamlit application.
- PDF and image upload.
- Automatic document text extraction.
- OCR-based scanned document processing.
- Structured medical information extraction.
- Groq LLM integration.
- AI-powered report explanations.
- Interactive medical chatbot.
- Report history using SQLite.
- Downloadable PDF summaries.
- Secure API configuration.
- GitHub repository.
- Deployed web application.
- Optional AI video assistant.

---

# 22. PROJECT SUCCESS CRITERIA

The project will be considered complete when:

1. Users can upload supported medical documents.
2. The application extracts text successfully.
3. Medical values and reference ranges are extracted and validated.
4. Groq generates understandable explanations.
5. Users can ask questions about uploaded reports.
6. The chatbot maintains relevant conversation context.
7. Users can download simplified PDF summaries.
8. Previous report records can be retrieved and deleted.
9. The application handles common processing and API errors.
10. The application is deployed and accessible online.

# FINAL GOAL

Build MediExplain AI as a complete Generative AI application demonstrating practical skills in:

- Python Programming
- Generative AI
- Large Language Models
- Prompt Engineering
- Groq API Integration
- OCR
- NLP
- Document Understanding
- Conversational AI
- Streamlit
- Database Management
- API Development
- AI Application Deployment

The development must follow a modular architecture, with each module implemented and tested independently before integration.