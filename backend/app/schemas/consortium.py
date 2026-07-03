from datetime import datetime
from typing import Optional

from pydantic import BaseModel

class ConsortiumEntryBase(BaseModel):
    project_id: int
    entry_data: str

class ConsortiumEntryCreate(ConsortiumEntryBase):
    pass

class ConsortiumEntryInDB(ConsortiumEntryBase):
    id: int
    created_at: datetime

    class Config:
        from_attributes = True

class ConsortiumEntry(ConsortiumEntryInDB):
    pass
