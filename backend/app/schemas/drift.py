from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel

class DriftEventBase(BaseModel):
    project_id: int
    score: float
    classification: str
    evidence_snippets: str # JSON string

class DriftEventCreate(DriftEventBase):
    pass

class DriftEventInDB(DriftEventBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class DriftEvent(DriftEventInDB):
    pass
