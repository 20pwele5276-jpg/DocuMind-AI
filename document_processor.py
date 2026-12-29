
from pathlib import Path

from pypdf import PdfReader
from docx import Document
from langchain_text_splitters import RecursiveCharacterTextSplitter


SUPPORTED_EXTENSIONS = {".pdf", ".docx", ".txt"}


def extract_text(file_path):
    """Extract text and page information from a supported document."""

    file_path = Path(file_path)
    extension = file_path.suffix.lower()

    pages = []

    if extension == ".pdf":
        reader = PdfReader(str(file_path))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text() or ""

            if text.strip():
                pages.append({
                    "text": text.strip(),
                    "page": page_number
                })

    elif extension == ".docx":
        document = Document(str(file_path))

        text = "\n".join(
            paragraph.text
            for paragraph in document.paragraphs
            if paragraph.text.strip()
        )

        if text.strip():
            pages.append({
                "text": text.strip(),
                "page": None
            })

    elif extension == ".txt":
        text = file_path.read_text(
            encoding="utf-8",
            errors="replace"
        )

        if text.strip():
            pages.append({
                "text": text.strip(),
                "page": None
            })

    else:
        raise ValueError("Unsupported document format.")

    if not pages:
        raise ValueError(
            "No readable text found in this document."
        )

    return pages


def split_into_chunks(pages, document_name):
    """Split extracted text while preserving source information."""

    splitter = RecursiveCharacterTextSplitter(
        chunk_size=1500,
        chunk_overlap=200,
        separators=["\n\n", "\n", ". ", " ", ""]
    )

    chunks = []

    for page_data in pages:

        page_chunks = splitter.split_text(page_data["text"])

        for chunk in page_chunks:

            if not chunk.strip():
                continue

            chunks.append({
                "text": chunk,
                "metadata": {
                    "document_name": document_name,
                    "page": page_data["page"],
                    "chunk_id": len(chunks)
                }
            })

    if not chunks:
        raise ValueError("Document could not be divided into readable chunks.")

    return chunks


def process_document(file_path):
    """Complete document processing pipeline."""

    file_path = Path(file_path)

    if file_path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            "Only PDF, DOCX and TXT files are supported."
        )

    pages = extract_text(file_path)

    chunks = split_into_chunks(
        pages,
        file_path.name
    )

    print(f"Document: {file_path.name}")
    print(f"Pages extracted: {len(pages)}")
    print(f"Chunks created: {len(chunks)}")

    return chunks
