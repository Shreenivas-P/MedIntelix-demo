from io import BytesIO

import fitz
import pytesseract
from PIL import Image, ImageEnhance, ImageFilter


def preprocess_image(image):
    if image.mode not in ("L", "RGB"):
        image = image.convert("RGB")
    image = image.filter(ImageFilter.MedianFilter())
    image = ImageEnhance.Contrast(image).enhance(1.5)
    image = ImageEnhance.Sharpness(image).enhance(1.25)
    return image


def extract_text_from_image(image):
    try:
        processed = preprocess_image(image)
        text = pytesseract.image_to_string(processed)
        return text.strip()
    except pytesseract.pytesseract.TesseractNotFoundError as exc:
        raise RuntimeError(
            "Tesseract OCR is not installed or is not available on PATH."
        ) from exc
    except Exception as exc:
        raise RuntimeError("OCR could not process the uploaded image.") from exc


def extract_text_from_pdf(pdf_bytes):
    try:
        text = []
        with fitz.open(stream=pdf_bytes, filetype="pdf") as document:
            matrix = fitz.Matrix(2, 2)
            for page in document:
                pixmap = page.get_pixmap(matrix=matrix, alpha=False)
                image = Image.open(BytesIO(pixmap.tobytes("png")))
                page_text = extract_text_from_image(image)
                if page_text:
                    text.append(page_text)
        return "\n".join(text).strip()
    except RuntimeError:
        raise
    except Exception as exc:
        raise RuntimeError("Scanned PDF OCR failed.") from exc
