from pydantic import BaseModel, Field
from typing import Dict, Tuple

class ClinicalRange(BaseModel):
    unit: str
    optimal: Tuple[float, float]
    standard: Tuple[float, float]
    critical_low: float
    critical_high: float

class HardenedBiomarkerEngine:
    """
    Deterministic Safety Layer. 
    Strictly validates biomarker data against clinical schemas.
    """
    def __init__(self):
        # In production, this loads from a versioned JSON/Database
        self.registry: Dict[str, ClinicalRange] = {} 

    def analyze(self, marker: str, value: float) -> dict:
        ref = self.registry.get(marker)
        if not ref:
            return {"status": "untracked", "severity": "info"}
        
        if value < ref.critical_low or value > ref.critical_high:
            return {"status": "CRITICAL", "severity": "alert"}
        
        if ref.optimal[0] <= value <= ref.optimal[1]:
            return {"status": "OPTIMAL", "severity": "success"}
            
        return {"status": "STANDARD", "severity": "warning"}