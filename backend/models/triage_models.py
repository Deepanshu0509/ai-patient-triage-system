from pydantic import BaseModel, Field
from typing import List, Optional

class TriageRequest(BaseModel):
    patient_name: str = Field(..., min_length=1)
    age: int = Field(..., gt=0)
    gender: str = Field(..., min_length=1)
    symptoms: List[str] = Field(..., min_items=1)
    medical_history_notes: Optional[str] = None