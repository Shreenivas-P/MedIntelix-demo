import fitz

from modules.ocr_processor import extract_text_from_pdf


def read_pdf(uploaded_file):
    pdf_bytes = uploaded_file.getvalue()
    with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
        pages = []
        for page in document:
            pages.append(page.get_text("text"))
        text = "\n".join(pages).strip()
    if not text:
        text = extract_text_from_pdf(pdf_bytes)
    if not text:
        raise ValueError("No readable text could be extracted from this PDF.")
    return text
