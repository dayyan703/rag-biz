from uuid import uuid4

import chromadb

from config.settings import BASE_DIR
from src.embeddings.embedding_model import generate_embeddings

# Defining the location for vector storage
CHROMA_DB_PATH = BASE_DIR / "vector_store" / "chroma_data"


def get_chroma_collection():
    """Create or retrieve the persistent ChromaDB collection."""

    client = chromadb.PersistentClient(
        path=str(CHROMA_DB_PATH)
    )

    collection = client.get_or_create_collection(
        name="business_documents",
        metadata={"hnsw:space": "cosine"}
    )

    return collection

def add_documents_to_collection(documents):
    """Generate embeddings and store document chunks in ChromaDB."""

    if not documents:
        return 0

    collection = get_chroma_collection()
    
    texts = [document.page_content for document in documents]

    embeddings = generate_embeddings(
        texts,
        task_type="RETRIEVAL_DOCUMENT"
    )

    ids = [str(uuid4()) for _ in documents]

    metadatas = [document.metadata for document in documents]

    collection.add(
        ids=ids,
        embeddings=embeddings,
        documents=texts,
        metadatas=metadatas
    )

    return len(documents)