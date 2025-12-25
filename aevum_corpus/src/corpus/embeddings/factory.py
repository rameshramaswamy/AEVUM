from langchain_google_vertexai import VertexAIEmbeddings
from langchain_openai import OpenAIEmbeddings
import os

class EmbeddingFactory:
    @staticmethod
    def get_provider():
        provider = os.getenv("EMBEDDING_PROVIDER", "vertexai")
        if provider == "vertexai":
            return VertexAIEmbeddings(model_name="textembedding-gecko@latest")
        elif provider == "openai":
            return OpenAIEmbeddings(model="text-embedding-3-small")
        raise ValueError(f"Unsupported provider: {provider}")