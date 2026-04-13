"""
Resume parser — supports PDF and plain text files.
"""
import io


def extract_text(uploaded_file) -> str:
    """
    Accepts a Streamlit UploadedFile object.
    Returns the extracted text as a string.
    """
    filename = uploaded_file.name.lower()

    if filename.endswith(".pdf"):
        return _parse_pdf(uploaded_file)
    else:
        # Plain text / TXT
        try:
            return uploaded_file.read().decode("utf-8", errors="ignore")
        except Exception:
            return ""


def _parse_pdf(uploaded_file) -> str:
    try:
        import PyPDF2
        reader = PyPDF2.PdfReader(io.BytesIO(uploaded_file.read()))
        pages  = [page.extract_text() or "" for page in reader.pages]
        return "\n".join(pages)
    except ImportError:
        # Fallback if PyPDF2 not installed
        return uploaded_file.read().decode("utf-8", errors="ignore")
    except Exception:
        return ""