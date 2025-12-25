import datetime
import json
from google.cloud import aiplatform
from src.nexus.models.uhs import LabResult

class LabParser:
    """
    Enterprise-grade parser to convert Lab PDFs into structured data.
    Uses LLM (Gemini/PaLM) to reason over messy OCR text.
    """
    def __init__(self, model_name="gemini-1.5-flash"):
        self.model = aiplatform.GenerativeModel(model_name)

    async def parse_report(self, user_id: str, raw_text: str) -> List[LabResult]:
        prompt = f"""
        Extract blood biomarkers from the following clinical report text.
        Return ONLY a JSON list of objects with: 
        marker_name, value, unit, reference_range_min, reference_range_max.
        Report Text: {raw_text}
        """
        
        response = await self.model.generate_content_async(prompt)
        parsed_data = json.loads(response.text)
        
        results = []
        for item in parsed_data:
            results.append(LabResult(
                user_id=user_id,
                test_date=datetime.utcnow(), # In prod, extract from text
                **item
            ))
        return results