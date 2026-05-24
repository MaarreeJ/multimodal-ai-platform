from langchain_openai import OpenAIEmbeddings
from core.config import OPENAI_API_KEY
from core.constants import EMBEDDING_MODEL


def get_embedding_model():

    embeddings = OpenAIEmbeddings(
        model=EMBEDDING_MODEL,
        openai_api_key=OPENAI_API_KEY
    )

    return embeddings