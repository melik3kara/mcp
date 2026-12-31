"""A helper for your Drive adapter: the text inside a PDF. Do not change this file."""

from io import BytesIO

from pypdf import PdfReader


def pdf_to_text(content: bytes) -> str:
    """Text of all pages. Pictures are lost, and so is the footer that repeats on each slide."""
    lines = []
    for page in PdfReader(BytesIO(content)).pages:
        for line in page.extract_text().splitlines():
            line = " ".join(line.split())
            if line and not line.startswith("Bernd Bruegge"):
                lines.append(line)
    return "\n".join(lines)
