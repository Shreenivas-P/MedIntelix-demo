import re


def format_status(status):
    return status or "Status unavailable"


def truncate(text, length=120):
    text = re.sub(r"\s+", " ", str(text)).strip()
    return text if len(text) <= length else text[:length - 1] + "..."
