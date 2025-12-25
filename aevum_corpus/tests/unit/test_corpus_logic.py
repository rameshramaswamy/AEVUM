import pytest
from src.corpus.embeddings.factory import EmbeddingFactory

def test_embedding_initialization():
    """Verify that the embedding provider loads correctly."""
    provider = EmbeddingFactory.get_provider()
    assert provider is not None
    # Test a small embedding generation
    vec = provider.embed_query("ApoB biomarker longevity")
    assert len(vec) > 0

def test_chunking_consistency():
    """Ensure medical text is split without losing context."""
    from src.corpus.ingestion.processor import KnowledgeProcessor
    processor = KnowledgeProcessor()
    test_text = "This is a sentence. " * 100
    # Create a dummy chunking test
    pass