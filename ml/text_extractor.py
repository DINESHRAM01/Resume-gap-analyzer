"""
Text extraction from PDF and DOCX files.
Reusable module for resume and job description uploads.
"""
import io
import logging

logger = logging.getLogger(__name__)


def extract_text_from_pdf(file_stream):
    """Extract text from PDF file. file_stream: file-like or bytes."""
    try:
        import PyPDF2
        if hasattr(file_stream, 'read'):
            reader = PyPDF2.PdfReader(file_stream)
        else:
            reader = PyPDF2.PdfReader(io.BytesIO(file_stream))
        text_parts = []
        for page in reader.pages:
            t = page.extract_text()
            if t:
                text_parts.append(t)
        return '\n'.join(text_parts).strip() if text_parts else ''
    except Exception as e:
        logger.warning("PDF extraction failed: %s", e)
        return ''


def extract_text_from_docx(file_stream):
    """Extract text from DOCX file. file_stream: file-like or bytes."""
    try:
        from docx import Document
        if hasattr(file_stream, 'seek'):
            file_stream.seek(0)
        if hasattr(file_stream, 'read'):
            doc = Document(io.BytesIO(file_stream.read()))
        else:
            doc = Document(io.BytesIO(file_stream))
        return '\n'.join(p.text for p in doc.paragraphs).strip()
    except Exception as e:
        logger.warning("DOCX extraction failed: %s", e)
        return ''


def extract_text_from_file(file_storage):
    """
    Extract text from uploaded file (Flask FileStorage).
    Supports PDF and DOCX. Returns plain text or empty string.
    """
    if not file_storage or not getattr(file_storage, 'filename', None):
        return ''
    filename = file_storage.filename.lower()
    content = file_storage.read()
    if not content:
        return ''
    if filename.endswith('.pdf'):
        return extract_text_from_pdf(io.BytesIO(content))
    if filename.endswith('.docx'):
        return extract_text_from_docx(io.BytesIO(content))
    # Fallback: treat as plain text
    try:
        return content.decode('utf-8', errors='replace').strip()
    except Exception:
        return ''
