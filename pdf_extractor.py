"""
REXUMA AI - PDF Extraction Module
Team: NEXORYTH
Tagline: From Resume to Opportunity.

Handles PDF validation, text extraction, page counting, and scanned/image detection.
"""

import io
import re
from typing import Dict, Any, Union, BinaryIO

try:
    import pdfplumber
except ImportError:
    pdfplumber = None


def extract_text_from_pdf(
    pdf_source: Union[str, bytes, BinaryIO, io.BytesIO],
    max_size_mb: float = 10.0
) -> Dict[str, Any]:
    """
    Extracts text and metadata from a PDF file using pdfplumber.

    Parameters:
        pdf_source: File path, bytes, or file-like object (e.g. Streamlit UploadedFile)
        max_size_mb: Maximum allowed file size in megabytes (default 10 MB)

    Returns:
        dict containing:
            success (bool): Whether extraction succeeded
            text (str): Cleaned extracted text
            num_pages (int): Total number of pages
            char_count (int): Total characters in extracted text
            word_count (int): Total words in extracted text
            is_scanned (bool): True if document appears to be scanned/image-only
            error (str or None): Error message if extraction failed
            metadata (dict): Extracted PDF metadata dictionary
    """
    if pdfplumber is None:
        return {
            "success": False,
            "text": "",
            "num_pages": 0,
            "char_count": 0,
            "word_count": 0,
            "is_scanned": False,
            "error": "pdfplumber library is not installed in the environment.",
            "metadata": {}
        }

    try:
        # Check file size if bytes or file-like object with getbuffer/seek
        stream: Union[str, io.BytesIO]
        if isinstance(pdf_source, (bytes, bytearray)):
            size_mb = len(pdf_source) / (1024 * 1024)
            if size_mb > max_size_mb:
                return {
                    "success": False,
                    "text": "",
                    "num_pages": 0,
                    "char_count": 0,
                    "word_count": 0,
                    "is_scanned": False,
                    "error": f"File size ({size_mb:.2f} MB) exceeds maximum limit of {max_size_mb} MB.",
                    "metadata": {}
                }
            stream = io.BytesIO(pdf_source)
        elif hasattr(pdf_source, "read"):
            # Streamlit UploadedFile or file-like object
            content = pdf_source.read()
            size_mb = len(content) / (1024 * 1024)
            if size_mb > max_size_mb:
                return {
                    "success": False,
                    "text": "",
                    "num_pages": 0,
                    "char_count": 0,
                    "word_count": 0,
                    "is_scanned": False,
                    "error": f"File size ({size_mb:.2f} MB) exceeds maximum limit of {max_size_mb} MB.",
                    "metadata": {}
                }
            stream = io.BytesIO(content)
            # Reset seek position if original source supports it
            if hasattr(pdf_source, "seek"):
                pdf_source.seek(0)
        else:
            # Assume file path string
            stream = pdf_source

        extracted_pages = []
        metadata = {}

        with pdfplumber.open(stream) as pdf:
            metadata = pdf.metadata or {}
            num_pages = len(pdf.pages)

            if num_pages == 0:
                return {
                    "success": False,
                    "text": "",
                    "num_pages": 0,
                    "char_count": 0,
                    "word_count": 0,
                    "is_scanned": False,
                    "error": "The uploaded PDF document contains 0 pages.",
                    "metadata": metadata
                }

            for page_idx, page in enumerate(pdf.pages):
                page_text = page.extract_text(layout=True) or page.extract_text() or ""
                if page_text:
                    extracted_pages.append(page_text.strip())

        full_text = "\n\n".join(extracted_pages).strip()

        # Clean non-printable characters while preserving newlines & spacing
        cleaned_text = re.sub(r'[^\x09\x0A\x0D\x20-\x7E\xA0-\xFF]', ' ', full_text)
        cleaned_text = re.sub(r' {2,}', ' ', cleaned_text)

        # Check for scanned or image-based PDF
        alphanumeric_chars = len(re.findall(r'[a-zA-Z0-9]', cleaned_text))
        if alphanumeric_chars < 25:
            return {
                "success": False,
                "text": "",
                "num_pages": num_pages,
                "char_count": len(cleaned_text),
                "word_count": len(cleaned_text.split()),
                "is_scanned": True,
                "error": (
                    "This PDF appears to be a scanned image or empty document with no extractable text. "
                    "Optical Character Recognition (OCR) is not supported in this MVP release. "
                    "Please upload a standard text-based PDF resume."
                ),
                "metadata": metadata
            }

        return {
            "success": True,
            "text": cleaned_text,
            "num_pages": num_pages,
            "char_count": len(cleaned_text),
            "word_count": len(cleaned_text.split()),
            "is_scanned": False,
            "error": None,
            "metadata": metadata
        }

    except Exception as exc:
        return {
            "success": False,
            "text": "",
            "num_pages": 0,
            "char_count": 0,
            "word_count": 0,
            "is_scanned": False,
            "error": f"Failed to process PDF: {str(exc)}",
            "metadata": {}
        }
