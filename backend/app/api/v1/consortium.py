from typing import Any, List
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import deps
from app.models.consortium_entry import ConsortiumEntry
from app.schemas.consortium import ConsortiumEntryCreate
from app.services.consortium_service import ConsortiumService

router = APIRouter()

@router.post("/", response_model=dict)
async def create_consortium_entry(
    entry_in: ConsortiumEntryCreate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    entry = ConsortiumEntry(**entry_in.model_dump())
    db.add(entry)
    db.commit()
    db.refresh(entry)
    return {"success": True, "data": entry, "error": None, "timestamp": entry.created_at}

@router.get("/{project_id}", response_model=dict)
async def get_consortium_ledger(
    project_id: int,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    entries = db.query(ConsortiumEntry).filter(ConsortiumEntry.project_id == project_id).order_by(ConsortiumEntry.created_at.desc()).all()
    return {"success": True, "data": entries, "error": None, "timestamp": datetime.utcnow()}
