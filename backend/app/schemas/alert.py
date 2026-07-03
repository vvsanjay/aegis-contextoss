from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class AlertBase(BaseModel):
    project_id: int
    title: str
    description: Optional[str] = None
    severity: str
    is_read: bool = False

class AlertCreate(AlertBase):
    pass

class AlertUpdate(AlertBase):
    title: Optional[str] = None
    description: Optional[str] = None
    severity: Optional[str] = None
    is_read: Optional[bool] = None

class AlertInDB(AlertBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class Alert(AlertInDB):
    pass
