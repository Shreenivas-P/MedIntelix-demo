from pathlib import Path

from config import MAX_UPLOAD_BYTES, SUPPORTED_IMAGE_TYPES, SUPPORTED_PDF_TYPES


class ValidationError(ValueError):
    pass


def validate_uploaded_file(uploaded_file):
    if uploaded_file is None:
        raise ValidationError("Please select a report file.")

    suffix = Path(uploaded_file.name).suffix.lower().lstrip(".")
    if suffix not in SUPPORTED_PDF_TYPES + SUPPORTED_IMAGE_TYPES:
        raise ValidationError("Unsupported file type. Upload PDF, JPG, or PNG.")

    if uploaded_file.size > MAX_UPLOAD_BYTES:
        raise ValidationError("The selected file exceeds the configured upload limit.")
    return suffix
