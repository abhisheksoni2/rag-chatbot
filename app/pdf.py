from pathlib import Path
from pypdf import PdfReader
from app.models import ParsedDocument

MAX_PDF_SIZE_BYTES = 5 * 1024 * 1024  # 5MB


def parse_pdf(path: Path) -> ParsedDocument:
    if path.stat().st_size == 0:
        raise ValueError("Empty PDF")

    if path.stat().st_size > MAX_PDF_SIZE_BYTES:
        raise ValueError("PDF too large")

    try:
        reader = PdfReader(str(path))
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception as e:
        raise ValueError("Invalid PDF") from e

    if not text.strip():
        raise ValueError("PDF contains no readable text")

    return ParsedDocument(text=text.strip(), pages=len(reader.pages))
