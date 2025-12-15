from typing import List, Dict
from PyPDF2 import PdfReader


def extract_text_from_pdf(file_path: str) -> List[Dict]:
    """
    Extrai texto do PDF página por página.
    Retorna: [{page: int, text: str}]
    """
    reader = PdfReader(file_path)

    pages = []
    for i, page in enumerate(reader.pages):
        text = page.extract_text() or ""
        text = text.strip()

        if text:
            pages.append({
                "page": i + 1,
                "text": text
            })

    return pages
