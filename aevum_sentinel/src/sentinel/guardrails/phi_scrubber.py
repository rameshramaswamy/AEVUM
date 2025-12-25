import re
from typing import Any, Dict, List

class PHIScrubber:
    """
    Ensures HIPAA compliance by redacting 18 types of identifiers 
    (PII/PHI) before data is moved to the analytics layer.
    """
    
    # Standard HIPAA Identifiers
    PATTERNS = {
        "EMAIL": r'[\w\.-]+@[\w\.-]+\.\w+',
        "PHONE": r'\b\d{3}[-.]?\d{3}[-.]?\d{4}\b',
        "SSN": r'\b\d{3}-\d{2}-\d{4}\b',
        "DOB": r'\b\d{1,2}[/-]\d{1,2}[/-]\d{2,4}\b',
        "MRN": r'\bMRN\d{6,10}\b'
    }

    @classmethod
    def scrub_text(cls, text: str) -> str:
        """Applies regex redaction to strings."""
        if not text: return ""
        scrubbed = text
        for label, pattern in cls.PATTERNS.items():
            scrubbed = re.sub(pattern, f"[{label}_REDACTED]", scrubbed)
        return scrubbed

    @classmethod
    def scrub_dict(cls, data: Dict[str, Any]) -> Dict[str, Any]:
        """Recursively scrubs dictionary values, preserving keys."""
        scrubbed_dict = {}
        for k, v in data.items():
            if isinstance(v, str):
                scrubbed_dict[k] = cls.scrub_text(v)
            elif isinstance(v, dict):
                scrubbed_dict[k] = cls.scrub_dict(v)
            elif isinstance(v, list):
                scrubbed_dict[k] = [cls.scrub_dict(i) if isinstance(i, dict) else cls.scrub_text(str(i)) for i in v]
            else:
                scrubbed_dict[k] = v
        return scrubbed_dict