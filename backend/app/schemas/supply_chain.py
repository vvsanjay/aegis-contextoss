from datetime import datetime
from typing import Optional, List

from pydantic import BaseModel

class SupplyNodeBase(BaseModel):
    project_id: int
    name: str
    category: Optional[str] = None
    location: Optional[str] = None
    risk_score: float = 0.0

class SupplyNodeCreate(SupplyNodeBase):
    pass

class SupplyNodeUpdate(SupplyNodeBase):
    pass

class SupplyNodeInDB(SupplyNodeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

class SupplyNode(SupplyNodeInDB):
    pass

class RiskScoreBase(BaseModel):
    project_id: int
    score_type: str
    score: float

class RiskScoreCreate(RiskScoreBase):
    pass

class RiskScoreInDB(RiskScoreBase):
    id: int
    timestamp: datetime

    class Config:
        from_attributes = True

class RiskScore(RiskScoreInDB):
    pass
