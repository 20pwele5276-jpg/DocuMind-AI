
from pathlib import Path
import uuid

from langchain_huggingface import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_core.documents import Document

from llm_handler import generate_answer


DB_PATH = str(Path(__file__).parent / "chroma_db")


def get_embedding_model():

    return HuggingFaceEmbeddings(
        model_name="BAAI/bge-small-en-v1.5",
        model_kwargs={"device": "cpu"},
        encode_kwargs={"normalize_embeddings": True}
    )


def create_vector_database(chunks):

    if not chunks:
        raise ValueError("No document chunks were provided.")

    embedding_model = get_embedding_model()

    documents = []

    for chunk in chunks:

        if not chunk["text"].strip():
            continue

        documents.append(
            Document(
                page_content=chunk["text"],
                metadata=chunk["metadata"]
            )
        )

    if not documents:
        raise ValueError("No readable document content found.")

    collection_name = "documind_" + uuid.uuid4().hex[:12]

    vector_database = Chroma.from_documents(
        documents=documents,
        embedding=embedding_model,
        collection_name=collection_name,
        persist_directory=DB_PATH
    )

    print(f"Created collection: {collection_name}")
    print(f"Stored chunks: {len(documents)}")

    return vector_database


def search_documents(question, vector_database, k=5):

    return vector_database.similarity_search_with_score(
        question,
        k=k
    )


def answer_question(question, vector_database):

    results = search_documents(
        question,
        vector_database,
        k=5
    )

    if not results:
        return {
            "answer": "I could not find relevant information in your documents.",
            "sources": []
        }

    context = "\n\n".join(
        document.page_content
        for document, score in results
    )

    sources = [
        {
            "document_name": document.metadata.get("document_name"),
            "page": document.metadata.get("page"),
            "chunk_id": document.metadata.get("chunk_id")
        }
        for document, score in results
    ]

    answer = generate_answer(question, context)

    return {
        "answer": answer,
        "sources": sources
    }
