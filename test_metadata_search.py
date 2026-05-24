from services.retrieval_service import (
    RetrievalService
)

from core.config import FAISS_INDEX_PATH

retrieval = RetrievalService(
    FAISS_INDEX_PATH
)

docs = retrieval.metadata_search(
    query="transformer architecture",
    metadata_filter={
        "page_number": 1
    }
)

for doc in docs:

    print("\n")
    print(doc.page_content[:500])