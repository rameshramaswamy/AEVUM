from typing import List
from src.corpus.knowledge.biomarker_engine import BiomarkerEngine
from src.corpus.search.engine import HybridSearchEngine

class ContextAggregator:
    def __init__(self):
        self.search_engine = HybridSearchEngine()
        self.bio_engine = BiomarkerEngine()

    async def assemble_reasoning_packet(self, user_id: str, lab_results: List[dict]) -> dict:
        """
        Orchestrates user findings and medical literature retrieval.
        """
        # 1. Deterministically evaluate user's lab findings
        findings = []
        search_queries = []
        
        for res in lab_results:
            eval_data = self.bio_engine.evaluate(res['marker'], res['value'])
            findings.append(eval_data)
            
            # If a marker is not optimal, we prepare it as a search query for RAG
            if not eval_data.get("is_optimal"):
                search_queries.append(f"How to optimize {res['marker']} levels in longevity protocols")

        # 2. Retrieve relevant medical literature (RAG)
        medical_context = []
        for query in search_queries[:3]: # Limit to top 3 concerns to manage context window
            docs = await self.search_engine.similarity_search(query, limit=2)
            medical_context.extend([doc[0].page_content for doc in docs])

        # 3. Construct the Unified Context
        return {
            "user_id": user_id,
            "clinical_findings": findings,
            "medical_literature_context": medical_context,
            "summary_instruction": "Evaluate the clinical findings against the provided literature context."
        }
    

