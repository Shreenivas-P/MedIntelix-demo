MEDICAL_DISCLAIMER = (
    "This information is for educational purposes only and is not a diagnosis "
    "or a substitute for advice from a qualified healthcare professional."
)

UNSUPPORTED_PROHIBITIONS = (
    "Never invent missing values or reference ranges.",
    "Never diagnose a disease or prescribe medicine.",
    "Recommend professional consultation for clinical decisions.",
)


def validate_ai_text(text):
    if not text:
        return "The analysis is unavailable. Please review the extracted text or try again."
    return text.strip()
