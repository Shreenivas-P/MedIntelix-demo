from io import BytesIO

import fitz

from modules.pdf_reader import read_pdf
from modules.text_cleaner import clean_extracted_text


class Uploaded:
    name = "test.pdf"

    def __init__(self, data):
        self.data = data

    def getvalue(self):
        return self.data


def test_pdf_text_extraction():
    document = fitz.open()
    page = document.new_page()
    page.insert_text((72, 72), "Haemoglobin: 13.5 g/dL")
    data = document.tobytes()
    document.close()
    text = read_pdf(Uploaded(data))
    assert "Haemoglobin" in clean_extracted_text(text)
