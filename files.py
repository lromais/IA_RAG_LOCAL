from pypdf import PdfReader
from docx import Document

def read_file(path):
    if path.endswith(".pdf"):
        return "".join(p.extract_text() for p in PdfReader(path).pages)
    if path.endswith(".docx"):
        return "\n".join(p.text for p in Document(path).paragraphs)
    return open(path).read()

