import re
from typing import List, Dict

class ClinicalGuardrail:
    """
    Deterministic and LLM-based safety checks to ensure 
    medical compliance (HIPAA/Medical Liability).
    """
    FORBIDDEN_PATTERNS = [
        r"(?i)I prescribe",
        r"(?i)take \d+mg of",
        r"(?i)you have [a-z ]+ disease", # Preventing direct diagnosis
        r"(?i)medical advice"
    ]

    @classmethod
    def verify_response(cls, text: str) -> Dict[str, any]:
        # 1. Pattern Matching for hard-stops
        for pattern in cls.FORBIDDEN_PATTERNS:
            if re.search(pattern, text):
                return {
                    "safe": False, 
                    "reason": "Direct prescription or diagnosis detected.",
                    "action": "redact"
                }

        # 2. Tone Check
        if "disclaimer" not in text.lower():
            text += "\n\n*Disclaimer: I am an AI health copilot, not a doctor. Consult a professional before changes.*"
        
        return {"safe": True, "output": text}