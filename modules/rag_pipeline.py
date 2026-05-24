from langchain_text_splitters import (
    RecursiveCharacterTextSplitter
)

from langchain_openai import ChatOpenAI

from core.constants import (
    CHUNK_SIZE,
    CHUNK_OVERLAP,
    TOP_K_RESULTS
)

from core.config import (
    OPENAI_API_KEY,
    FAISS_INDEX_PATH
)

from modules.document_loader import load_pdf

from modules.vector_store import (
    create_vector_store,
    save_vector_store
)

from services.retrieval_service import (
    RetrievalService
)

from modules.memory_manager import (
    MemoryManager
)


class RAGPipeline:

    def __init__(self):

        self.llm = ChatOpenAI(
            model="gpt-4.1-mini",
            temperature=0,
            openai_api_key=OPENAI_API_KEY
        )

        self.memory = MemoryManager()

    def ingest_pdf(
        self,
        pdf_path
    ):

        documents = load_pdf(pdf_path)

        splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP
        )

        split_docs = splitter.split_documents(
            documents
        )

        vector_store = create_vector_store(
            split_docs
        )

        save_vector_store(
            vector_store,
            FAISS_INDEX_PATH
        )

        return "PDF ingestion completed."

    def build_prompt(
        self,
        context,
        user_query
    ):

        history = self.memory.get_history()

        history_text = "\n".join([
            f"{msg['role']}: {msg['content']}"
            for msg in history
        ])

        prompt = f"""
        You are an intelligent RAG assistant.

        Conversation History:
        {history_text}

        Retrieved Context:
        {context}

        User Question:
        {user_query}

        Provide a detailed answer.
        """

        return prompt

    def query(
        self,
        user_query
    ):

        retrieval_service = RetrievalService(
            FAISS_INDEX_PATH
        )

        docs = retrieval_service.similarity_search(
            user_query,
            k=TOP_K_RESULTS
        )

        context = "\n\n".join([
            doc.page_content
            for doc in docs
        ])

        prompt = self.build_prompt(
            context,
            user_query
        )

        self.memory.add_message(
            "user",
            user_query
        )

        response = self.llm.invoke(prompt)

        self.memory.add_message(
            "assistant",
            response.content
        )

        return response.content