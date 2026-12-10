
import fitz
from docx import Document
from pathlib import Path
from langchain_text_splitters import RecursiveCharacterTextSplitter

def extract_text(file_path: str) -> str:
    path = Path(file_path)
    extension = path.suffix.lower()

    if extension == ".pdf":
        doc = fitz.open(file_path)
        return "\n".join(page.get_text() for page in doc)

    elif extension == ".docx":
        doc = Document(file_path)
        return "\n".join(
            paragraph.text for paragraph in doc.paragraphs
        )

    elif extension == ".txt":
        return path.read_text(encoding="utf-8")

    else:
        raise ValueError("Unsupported file format")

def chunk_text(text: str) -> list[str]:

    if not text or not text.strip():
        return []

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=800,
        chunk_overlap=120,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = splitter.split_text(text)

    return chunks