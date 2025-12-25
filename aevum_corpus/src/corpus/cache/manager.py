from src.corpus.embeddings.factory import EmbeddingFactory
from src.corpus.cache.redis_store import RedisSemanticStore

class SemanticCacheManager:
    def __init__(self):
        self.embedder = EmbeddingFactory.get_provider()
        self.store = RedisSemanticStore()
        self.similarity_threshold = 0.05 # Lower is more similar in Cosine Distance

    async def get_cached_response(self, query: str):
        """Returns result from cache if a semantically similar query exists."""
        query_vector = self.embedder.embed_query(query)
        cached_result = self.store.search(query_vector, self.similarity_threshold)
        return cached_result, query_vector

    def save_to_cache(self, query: str, result: str, vector: list):
        """Saves a fresh RAG result to the semantic cache."""
        self.store.upsert(query, result, vector)