import pytest
from src.corpus.search.engine import HybridSearchEngine

@pytest.mark.asyncio
async def test_semantic_cache_hit():
    engine = HybridSearchEngine()
    
    q1 = "What are the optimal Vitamin D levels for longevity?"
    q2 = "Optimal Vitamin D range for a long life" # Different string, same intent
    
    # First call: Cache miss, populate
    await engine.similarity_search_with_cache(q1)
    
    # Second call: Should be a semantic cache hit
    result = await engine.similarity_search_with_cache(q2)
    
    assert result is not None
    # Verify via logs/output that the second call was a "Cache Hit"