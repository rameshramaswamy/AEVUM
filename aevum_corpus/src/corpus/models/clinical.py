from pydantic import BaseModel
from typing import List, Optional

class ClinicalFinding(BaseModel):
    marker: str
    value: float
    unit: str
    status: str
    is_optimal: bool

class ReasoningPacket(BaseModel):
    user_id: str
    findings: List[ClinicalFinding]
    literature_snippets: List[str]  