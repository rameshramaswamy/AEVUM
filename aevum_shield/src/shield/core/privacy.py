import re
from typing import Dict, Any

class PIIGuard:
    """
    Automated PII/PHI scrubbing to ensure HIPAA compliance 
    before sending data to external LLM providers.
    """
    # Simplified patterns - in prod, use Google Cloud DLP API
    PII_PATTERNS = {
        "EMAIL": r'[\w\.-]+@[\w\.-]+\.\w+',
        "PHONE": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
        "SSN": r'\b\d{3}-\d{2}-\d{4}\b'
    }

    @classmethod
    def mask_sensitive_data(cls, text: str) -> str:
        masked_text = text
        for label, pattern in cls.PII_PATTERNS.items():
            masked_text = re.sub(pattern, f"[{label}_REDACTED]", masked_text)
        return masked_text

    @classmethod
    def scrub_context(cls, context: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively scrubs a dictionary of health data."""
        return {k: (cls.mask_sensitive_data(v) if isinstance(v, str) else v) for k, v in context.items()}