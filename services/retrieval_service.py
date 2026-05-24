from langchain_community.vectorstores import FAISS

from services.embedding_service import EmbeddingService


class RetrievalService:

    def __init__(self, db_path):

        self.db_path = db_path

        self.embeddings = (
            EmbeddingService.load_embeddings()
        )

        self.vector_store = FAISS.load_local(
            db_path,
            self.embeddings,
            allow_dangerous_deserialization=True
        )

    def similarity_search(
        self,
        query,
        k=4
    ):

        docs = self.vector_store.similarity_search(
            query,
            k=k
        )

        return docs

    def metadata_search(
        self,
        query,
        metadata_filter,
        k=4
    ):

        docs = self.vector_store.similarity_search(
            query,
            k=k,
            filter=metadata_filter
        )

        return docs
    
    