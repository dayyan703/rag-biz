from pathlib import Path

from langchain_community.document_loaders import Docx2txtLoader, PyPDFLoader, TextLoader


def load_pdf(file_path: str):
    """Load a PDF and return its pages as Document objects."""

    loader = PyPDFLoader(file_path)
    documents = loader.load()

    return documents

def load_docx(file_path: str):
    """Load a DOCX file and return its content as a Document."""

    loader = Docx2txtLoader(file_path)
    documents = loader.load()

    return documents


def load_txt(file_path: str):
    """Load a TXT file and return its content as a Document."""

    loader = TextLoader(file_path, encoding="utf-8")
    documents = loader.load()

    return documents


def load_document(file_path: str):
    """Automatically detect the file type and load the document."""

    file_extension = Path(file_path).suffix.lower()

    if file_extension == ".pdf":
        return load_pdf(file_path)

    elif file_extension == ".docx":
        return load_docx(file_path)

    elif file_extension == ".txt":
        return load_txt(file_path)

    else:
        raise ValueError(
            f"Unsupported file format: {file_extension}"
        )
