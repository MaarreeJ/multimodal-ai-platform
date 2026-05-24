from langchain_openai import OpenAIEmbeddings

from core.config import OPENAI_API_KEY
from core.constants import EMBEDDING_MODEL


class EmbeddingService:

    @staticmethod
    def load_embeddings():

        embeddings = OpenAIEmbeddings(
            model=EMBEDDING_MODEL,
            openai_api_key=OPENAI_API_KEY
        )

        return embeddings
    
    
    