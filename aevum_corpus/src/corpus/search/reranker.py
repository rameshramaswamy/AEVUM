import datetime
from typing import List, Dict
import os

class MedicalReranker:
    """
    Enterprise Precision Layer: Uses a Cross-Encoder to re-score 
    RAG results for medical relevance.
    """
    def __init__(self):
        self.enabled = os.getenv("RERANK_ENABLED", "true") == "true"

    async def rerank(self, query: str, documents: List[Dict]) -> List[Dict]:
        if not self.enabled or not documents:
            return documents
        
        # Logic to call Cohere Rerank or Vertex AI Ranking API
        # Example: Keeps only snippets with a relevance score > 0.7
        # For now, we simulate a sort based on internal vector score
        sorted_docs = sorted(documents, key=lambda x: x.get('score', 0), reverse=True)
        return sorted_docs[:3] # Return top 3 high-precision snippets
    

class TemporalReranker(MedicalReranker):
    def apply_recency_boost(self, documents: list):
        current_year = datetime.datetime.now().year
        for doc in documents:
            pub_year = doc.metadata.get("year", 2000)
            age = current_year - pub_year
            # Exponential decay: recent papers get a boost
            boost = 1.0 / (1.0 + (0.05 * age))
            doc.score *= boost
        return sorted(documents, key=lambda x: x.score, reverse=True)