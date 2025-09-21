import fitz
import docx2txt
from pathlib import Path
from typing import Optional, Union, IO
import streamlit as st

# We import UploadedFile from its internal module to avoid import errors
# when the script is not run from the streamlit command line.
try:
    from streamlit.runtime.uploaded_file_manager import UploadedFile
except ImportError:
    # This is a fallback for local testing without Streamlit
    class UploadedFile:
        pass

def read_pdf(file: Union[Path, IO, UploadedFile]) -> Optional[str]:
    """
    Extracts text from a PDF file.
    Accepts a file path, a file-like object, or a Streamlit UploadedFile object.
    """
    try:
        if isinstance(file, Path):
            with fitz.open(str(file)) as doc:
                text = ""
                for page in doc:
                    text += page.get_text()
            return text
        elif isinstance(file, (IO, UploadedFile)):
            # Streamlit UploadedFile is a file-like object
            with fitz.open(stream=file.getvalue(), filetype="pdf") as doc:
                text = ""
                for page in doc:
                    text += page.get_text()
            return text
        else:
            st.warning(f"Unsupported file type for PDF reader: {type(file)}")
            return None
    except Exception as e:
        st.error(f"Error reading PDF file: {e}")
        return None

def read_docx(file: Union[Path, IO, UploadedFile]) -> Optional[str]:
    """
    Extracts text from a DOCX file.
    Accepts a file path, a file-like object, or a Streamlit UploadedFile object.
    """
    try:
        # docx2txt can handle a file-like object directly
        if isinstance(file, Path):
            return docx2txt.process(str(file))
        elif isinstance(file, (IO, UploadedFile)):
            return docx2txt.process(file)
    except Exception as e:
        st.error(f"Error reading DOCX file: {e}")
        return None
    return None

def read_file(file: Union[Path, UploadedFile]) -> Optional[str]:
    """
    Determines the file type and calls the appropriate reader function.
    """
    if isinstance(file, Path):
        if not file.exists():
            st.error(f"File not found: {file}")
            return None
        file_extension = file.suffix.lower()
    else: # It's an UploadedFile object
        file_extension = Path(file.name).suffix.lower()

    if file_extension == ".pdf":
        return read_pdf(file)
    elif file_extension == ".docx":
        return read_docx(file)
    else:
        st.warning(f"Unsupported file type: {file_extension}")
        return None