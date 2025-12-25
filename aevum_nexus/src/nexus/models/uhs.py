from typing import List, Optional, Dict, Any
from sqlmodel import SQLModel, Field, Column, JSON
from enum import Enum
from pydantic import BaseModel, Field, field_validator, ConfigDict
from datetime import datetime

class MetricType(str, Enum):
    HEART_RATE = "heart_rate"
    HRV = "hrv"
    GLUCOSE = "glucose"
    SLEEP_SCORE = "sleep_score"
    BLOOD_MARKER = "blood_marker"

class HealthMetric(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    user_id: str = Field(..., min_length=1)
    timestamp: datetime
    metric_type: str
    value: float
    source: str
    metadata: dict = Field(default_factory=dict)
    embedding: Optional[List[float]] = Field(sa_column=Column(Vector(1536)))

    @field_validator('value')
    @classmethod
    def check_clinical_sanity(cls, v: float, info):
        # Prevent outliers from corrupting AI reasoning
        if info.data.get('metric_type') == 'heart_rate' and (v < 30 or v > 220):
            return 0.0 # Flag for smoothing layer to interpolate
        return v

class LabResult(SQLModel, table=True):
    """Relational table for Biomarkers (Blood tests)."""
    __tablename__ = "lab_results"
    
    id: Optional[int] = Field(default=None, primary_key=True)
    user_id: str = Field(index=True)
    test_date: datetime
    marker_name: str = Field(index=True) # e.g., "ApoB"
    value: float
    unit: str
    reference_range_min: Optional[float] = None
    reference_range_max: Optional[float] = None