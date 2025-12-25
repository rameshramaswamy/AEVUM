from typing import Optional, Dict
from src.corpus.knowledge.reference_data import CLINICAL_RANGES

class BiomarkerEngine:
    """
    Deterministic evaluation of biomarkers. 
    Prevents LLM 'guesswork' on clinical values.
    """
    
    @staticmethod
    def evaluate(marker_name: str, value: float) -> Dict[str, Any]:
        reference = CLINICAL_RANGES.get(marker_name)
        if not reference:
            return {"status": "unknown", "range": "untracked"}

        # Determine clinical status based on thresholds
        status = "standard"
        for label, (low, high) in reference.items():
            if label == "unit": continue
            if low <= value < high:
                status = label
                break
        
        return {
            "marker": marker_name,
            "value": value,
            "unit": reference["unit"],
            "status": status,
            "is_optimal": status == "optimal"
        }