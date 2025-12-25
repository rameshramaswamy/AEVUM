from typing import Annotated, Dict, List, Optional, TypedDict, Union
from langchain_core.messages import BaseMessage
from pydantic import BaseModel, Field

def merge_messages(left: list, right: list) -> list:
    return left + right


class AgentState(TypedDict):
    messages: Annotated[List[BaseMessage], lambda x, y: x + y]
    user_health_data: dict
    clinical_context: str
    user_biography: str
    past_feedback: List[str] 
    loop_count: int          
    critique: Optional[str]  

class AgentResponse(BaseModel):
    insight: str
    data_points_used: int
    confidence_score: float = Field(description="0-1 score of evidence strength")
    missing_data_warning: Optional[str]

class HierarchicalMemory(BaseModel):
    static_bio: str
    recent_events: List[str] # Last 5 critical user interactions
    biomarker_trends: Dict[str, str] # e.g., {"ApoB": "Decreasing", "HRV": "Stable"}