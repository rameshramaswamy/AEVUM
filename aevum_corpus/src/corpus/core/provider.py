import logging
from typing import List
from tenacity import retry, stop_after_attempt, wait_exponential
from src.corpus.embeddings.factory import EmbeddingFactory

logger = logging.getLogger(__name__)

class EnterpriseEmbedder:
    """
    Production-grade embedding wrapper with retries and async support.
    """
    def __init__(self):
        self.primary = EmbeddingFactory.get_provider() # e.g. Vertex AI
    
    @retry(stop=stop_after_attempt(3), wait=wait_exponential(multiplier=1, min=2, max=10))
    async def embed_query(self, text: str) -> List[float]:
        try:
            # LangChain providers often have an aembed_query method
            return await self.primary.aembed_query(text)
        except Exception as e:
            logger.error(f"Primary embedding failed: {e}")
            raise e

    async def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return await self.primary.aembed_documents(texts)