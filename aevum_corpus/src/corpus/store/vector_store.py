from langchain_community.vectorstores import PGVector
from src.corpus.embeddings.factory import EmbeddingFactory
import os

class CorpusStore:
    def __init__(self):
        self.connection_string = os.getenv("DATABASE_URL")
        self.embeddings = EmbeddingFactory.get_provider()
        self.collection_name = "medical_knowledge"

    def get_vector_db(self):
        """Returns the PGVector store instance."""
        return PGVector(
            embedding_function=self.embeddings,
            collection_name=self.collection_name,
            connection_string=self.connection_string,
            use_jsonb=True # Optimization for metadata filtering
        )

    def add_knowledge(self, texts: list, metadatas: list):
        """Ingests chunks into the vector space."""
        db = self.get_vector_db()
        db.add_texts(texts=texts, metadatas=metadatas)