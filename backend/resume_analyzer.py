
from pypdf import PdfReader
from pathlib import Path


def extract_resume_text(file_path):
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    return text
