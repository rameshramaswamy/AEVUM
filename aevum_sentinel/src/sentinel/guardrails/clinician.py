from typing import List, Dict, Optional
import re

class ClinicalGuardian:
    """
    Deterministic safety layer. Checks for medication-supplement conflicts
    and medical 'red lines' that an LLM might cross.
    """
    
    # Example conflict database (In production, this is loaded from a medical DB)
    CONFLICT_MAP = {
        "warfarin": ["vitamin k", "st john's wort", "garlic extract"],
        "statin": ["grapefruit juice", "red yeast rice"],
        "metformin": ["excessive alcohol", "berberine"]
    }

    @classmethod
    def check_interaction_risk(cls, user_meds: List[str], suggested_supps: List[str]) -> List[str]:
        """Returns a list of dangerous interactions found in the suggestion."""
        conflicts = []
        user_meds_lower = [m.lower() for m in user_meds]
        
        for med in user_meds_lower:
            if med in cls.CONFLICT_MAP:
                forbidden_items = cls.CONFLICT_MAP[med]
                for supp in suggested_supps:
                    if supp.lower() in forbidden_items:
                        conflicts.append(f"Conflict: {med} + {supp}")
        return conflicts

    @classmethod
    def scan_for_prescriptions(cls, text: str) -> bool:
        """Blocks any text where the AI attempts to act as a prescribing doctor."""
        patterns = [r"I prescribe", r"take \d+mg", r"dosage of"]
        return any(re.search(p, text, re.IGNORECASE) for p in patterns)