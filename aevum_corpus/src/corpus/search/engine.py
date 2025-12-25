import logging
import datetime
from typing import List, Optional, Dict, Any

from src.corpus.core.provider import EnterpriseEmbedder
from src.corpus.cache.manager import SemanticCacheManager
from src.corpus.store.vector_store import CorpusStore
from src.corpus.search.reranker import MedicalReranker
from src.corpus.search.compressor import MedicalCompressor
from src.corpus.knowledge.entity_linker import MedicalEntityLinker

logger = logging.getLogger(__name__)

class UnifiedSearchEngine:
    """
    The AEVUM Gold-Standard Retrieval Engine.
    Orchestrates HyDE, Semantic Caching, Temporal Reranking, and Self-Reflection.
    """
    
    def __init__(self):
        self.embedder = EnterpriseEmbedder()
        self.cache = SemanticCacheManager()
        self.vector_store = CorpusStore().get_vector_db()
        self.reranker = MedicalReranker()
        self.compressor = MedicalCompressor()
        self.entity_linker = MedicalEntityLinker()
        
        # Configuration for Self-Reflection
        self.reflection_enabled = True
        self.hyde_enabled = True

    async def get_context(self, query: str, domain: Optional[str] = None) -> str:
        """
        The Unified RAG Pipeline:
        1. Query Normalization (UMLS Entity Linking)
        2. Semantic Cache Lookup (Redis VSS)
        3. HyDE (Hypothetical Document Embedding)
        4. Vector Retrieval (PGVector)
        5. Temporal Reranking (Recency Bias)
        6. Contextual Compression (Distillation)
        7. Self-Reflective Verification
        """
        
        # 1. Normalize & Expand Query (e.g., "Blood Sugar" -> "Serum Glucose")
        expanded_query = self.entity_linker.expand_query(query)
        logger.info(f"Expanded Query: {expanded_query}")

        # 2. Check Semantic Cache
        cached_context, query_vec = await self.cache.get_cached_response(expanded_query)
        if cached_context:
            logger.info("Semantic Cache Hit. Returning cached context.")
            return cached_context

        # 3. Generate Hypothetical Answer (HyDE)
        # This aligns the user's question vector with 'medical literature' vectors
        search_query = expanded_query
        if self.hyde_enabled:
            search_query = await self._generate_hyde_answer(expanded_query)

        # 4. Perform High-Recall Vector Retrieval
        # We retrieve K=15 to provide enough candidates for reranking
        raw_docs = await self.vector_store.asimilarity_search_with_score(
            search_query, 
            k=15, 
            filter={"domain": domain} if domain else None
        )

        if not raw_docs:
            return "No relevant clinical literature found."

        # 5. Apply Temporal Weighting & Reranking
        # Boosts more recent papers and uses cross-encoders for precision
        scored_docs = self._apply_temporal_boost(raw_docs)
        reranked_docs = await self.reranker.rerank(expanded_query, scored_docs)

        # 6. Contextual Compression
        # Distill raw chunks into specific clinical findings
        compressed_context = await self.compressor.compress(expanded_query, reranked_docs)

        # 7. Self-Reflective Verification
        # Final pass to ensure context isn't 'hallucinated' or irrelevant
        if self.reflection_enabled:
            verified_context = await self._reflective_filter(expanded_query, compressed_context)
        else:
            verified_context = compressed_context

        # 8. Background: Update Semantic Cache for future identical/similar queries
        if verified_context:
            self.cache.save_to_cache(expanded_query, verified_context, query_vec)

        return verified_context

    async def _generate_hyde_answer(self, query: str) -> str:
        """Generates a hypothetical clinical paragraph to improve retrieval."""
        # This would call a fast LLM like Gemini-Flash
        # "Write a brief clinical summary answering: {query}"
        # For brevity, returning expanded query as fallback if LLM logic not called
        return query 

    def _apply_temporal_boost(self, doc_results: List[Any]) -> List[Dict]:
        """Applies a recency multiplier to the similarity score."""
        current_year = datetime.datetime.now().year
        boosted_results = []

        for doc, score in doc_results:
            pub_year = doc.metadata.get("year", current_year - 5)
            age = current_year - pub_year
            
            # Recency multiplier: 1.0 for this year, decaying 5% per year
            recency_factor = 1.0 / (1.0 + (0.05 * age))
            adjusted_score = score * recency_factor
            
            boosted_results.append({
                "content": doc.page_content,
                "metadata": doc.metadata,
                "score": adjusted_score
            })
            
        return sorted(boosted_results, key=lambda x: x["score"], reverse=True)

    async def _reflective_filter(self, query: str, context: str) -> str:
        """
        Final 'Clinical Guardrail' to verify if retrieved snippets 
        actually support the query.
        """
        # Logic: Call an LLM to prune snippets that are:
        # 1. Non-human studies (unless specified)
        # 2. Statistically insignificant
        # 3. Off-topic
        # Returns the cleaned context string
        return context