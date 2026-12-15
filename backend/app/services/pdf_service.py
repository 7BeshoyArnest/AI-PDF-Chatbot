
import pymupdf


def extract_pdf_text(pdf_bytes: bytes) -> tuple[str, int]:
    """
    Extract text from a PDF file.

    Returns:
        Extracted text and number of pages.
    """
    document = pymupdf.open(stream=pdf_bytes, filetype="pdf")

    pages_text = []

    for page in document:
        text = page.get_text()
        if text.strip():
            pages_text.append(text)

    page_count = len(document)
    document.close()

    extracted_text = "\n".join(pages_text)

    return extracted_text, page_count
