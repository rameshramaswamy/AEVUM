import os
from src.corpus.ingestion.processor import KnowledgeProcessor
from src.corpus.ingestion.tagger import MedicalTagger
from src.corpus.store.vector_store import CorpusStore

class IngestionOrchestrator:
    def __init__(self):
        self.processor = KnowledgeProcessor()
        self.tagger = MedicalTagger()
        self.store = CorpusStore()

    async def ingest_file(self, file_path: str):
        print(f"Processing: {os.path.basename(file_path)}...")
        
        # 1. Extract and Chunk
        chunks = self.processor.process_file(file_path)
        if not chunks:
            return
        
        # 2. Tag the document based on the first chunk's content
        metadata_tags = await self.tagger.tag_document(chunks[0].page_content)
        
        # 3. Apply metadata to all chunks
        texts = []
        metadatas = []
        for chunk in chunks:
            texts.append(chunk.page_content)
            # Merge PDF metadata with our AI tags
            meta = chunk.metadata
            meta.update(metadata_tags)
            meta["source_file"] = os.path.basename(file_path)
            metadatas.append(meta)

        # 4. Save to Vector Store (PGVector)
        self.store.add_knowledge(texts, metadatas)
        print(f"Successfully ingested {len(chunks)} chunks into domain: {metadata_tags['domain']}")