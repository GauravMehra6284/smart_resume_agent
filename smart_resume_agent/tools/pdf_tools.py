"""PDF extraction tools for resume analysis."""

from pathlib import Path

from PyPDF2 import PdfReader


def extract_pdf_text(filepath: str) -> str:
    """Extract text content from a PDF file.

    Args:
        filepath: Absolute or relative path to the PDF file.

    Returns:
        Extracted text content as a string. Returns empty string if extraction fails.
    """
    path = Path(filepath)
    if not path.exists():
        return f"Error: File not found: {filepath}"
    if path.suffix.lower() != ".pdf":
        return f"Error: File is not a PDF: {filepath}"

    try:
        reader = PdfReader(str(path))
        text_parts: list[str] = []
        for page in reader.pages:
            page_text = page.extract_text()
            if page_text:
                text_parts.append(page_text)
        return "\n\n".join(text_parts) if text_parts else ""
    except Exception as e:
        return f"Error extracting PDF: {str(e)}"
