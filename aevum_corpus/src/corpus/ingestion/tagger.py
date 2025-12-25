import json
from google.cloud import aiplatform
from typing import Dict, List

class MedicalTagger:
    """
    Uses LLM to automatically categorize medical literature 
    into clinical domains for high-fidelity RAG filtering.
    """
    DOMAINS = ["Cardiovascular", "Metabolic", "Neurological", "Longevity", "Nutritional", "Hormonal"]

    def __init__(self, model_name="gemini-1.5-flash"):
        self.model = aiplatform.GenerativeModel(model_name)

    async def tag_document(self, text_sample: str) -> Dict[str, str]:
        """Analyzes the first 2000 characters to determine the domain."""
        prompt = f"""
        Analyze this medical text and categorize it into exactly one of these domains: {self.DOMAINS}.
        Return ONLY a JSON object with 'domain' and a 1-sentence 'summary'.
        
        Text: {text_sample[:2000]}
        """
        try:
            response = await self.model.generate_content_async(prompt)
            # Basic cleanup of LLM response to ensure valid JSON
            clean_json = response.text.replace("```json", "").replace("```", "").strip()
            return json.loads(clean_json)
        except Exception as e:
            print(f"Tagging failed: {e}")
            return {"domain": "General", "summary": "Medical literature."}