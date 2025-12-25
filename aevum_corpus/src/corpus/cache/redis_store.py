import redis
import numpy as np
from redis.commands.search.field import VectorField, TextField
from redis.commands.search.indexDefinition import IndexDefinition, IndexType
from redis.commands.search.query import Query

class RedisSemanticStore:
    """
    Enterprise-grade Semantic Cache using Redis Vector Similarity Search (VSS).
    """
    def __init__(self, host='localhost', port=6379, index_name="semantic_cache"):
        self.client = redis.Redis(host=host, port=port, decode_responses=False)
        self.index_name = index_name
        self.vector_dim = 1536  # Matches OpenAI/Vertex default
        self._ensure_index()

    def _ensure_index(self):
        """Creates the Redis HNSW index for vector search if it doesn't exist."""
        try:
            self.client.ft(self.index_name).info()
        except:
            schema = (
                TextField("query_text"),
                TextField("result_text"),
                VectorField("query_vector", "HNSW", {
                    "TYPE": "FLOAT32", "DIM": self.vector_dim, "DISTANCE_METRIC": "COSINE"
                })
            )
            self.client.ft(self.index_name).create_index(
                fields=schema, definition=IndexDefinition(prefix=["cache:"], index_type=IndexType.HASH)
            )

    def search(self, vector: list, threshold: float = 0.05):
        """
        Finds the most similar query. 
        Note: COSINE distance in Redis (0 = identical, 1 = orthogonal).
        """
        # Redis VSS query syntax
        query = (
            Query(f"*=>[KNN 1 @query_vector $vec as score]")
            .sort_by("score")
            .return_fields("query_text", "result_text", "score")
            .paging(0, 1)
            .dialect(2)
        )
        
        vector_bytes = np.array(vector).astype(np.float32).tobytes()
        results = self.client.ft(self.index_name).search(query, query_params={"vec": vector_bytes})
        
        if results.docs:
            score = float(results.docs[0].score)
            if score <= threshold: # High similarity
                return results.docs[0].result_text
        return None

    def upsert(self, query_text: str, result_text: str, vector: list):
        """Stores a new query-result pair in the cache."""
        key = f"cache:{hash(query_text)}"
        self.client.hset(key, mapping={
            "query_text": query_text,
            "result_text": result_text,
            "query_vector": np.array(vector).astype(np.float32).tobytes()
        })