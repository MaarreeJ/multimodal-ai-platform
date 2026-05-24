from langchain_community.vectorstores import FAISS

from services.embedding_service import (
    EmbeddingService
)


def create_vector_store(documents):

    embeddings = (
        EmbeddingService.load_embeddings()
    )

    vector_store = FAISS.from_documents(
        documents,
        embeddings
    )

    return vector_store


def save_vector_store(
    vector_store,
    path
):

    vector_store.save_local(path)


def load_vector_store(path):

    embeddings = (
        EmbeddingService.load_embeddings()
    )

    vector_store = FAISS.load_local(
        path,
        embeddings,
        allow_dangerous_deserialization=True
    )

    return vector_store