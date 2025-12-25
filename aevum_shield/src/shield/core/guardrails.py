from typing import List

class OutputGuardrail:
    """
    Scans AI responses for 'Hallucination Patterns' or 
    forbidden medical advice/PII leaks.
    """
    FORBIDDEN_PHRASES = ["as a doctor", "I prescribe", "clinical diagnosis"]

    @classmethod
    def validate_response(cls, ai_output: str) -> str:
        # Check for medical liability phrases
        for phrase in cls.FORBIDDEN_PHRASES:
            if phrase in ai_output.lower():
                return "I'm sorry, I can provide health insights, but I cannot offer clinical prescriptions."
        
        # Final scrub for any missed PII patterns (using the PIIGuard from before)
        from src.shield.core.privacy import PIIGuard
        return PIIGuard.mask_sensitive_data(ai_output)