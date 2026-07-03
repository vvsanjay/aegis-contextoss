from typing import Any, List, Optional
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import deps
from app.models.alert import Alert
from app.schemas.alert import AlertCreate, AlertUpdate
from app.services.alert_service import AlertService

router = APIRouter()

@router.post("/", response_model=dict)
async def create_alert(
    alert_in: AlertCreate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    alert = Alert(**alert_in.model_dump())
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return {"success": True, "data": alert, "error": None, "timestamp": alert.created_at}

@router.get("/{project_id}", response_model=dict)
async def get_alerts_for_project(
    project_id: int,
    severity: Optional[str] = None,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    alerts = db.query(Alert).filter(Alert.project_id == project_id)
    if severity:
        alerts = alerts.filter(Alert.severity == severity)
    alerts = alerts.order_by(Alert.created_at.desc()).all()
    return {"success": True, "data": alerts, "error": None, "timestamp": datetime.utcnow()}

@router.put("/{alert_id}", response_model=dict)
async def update_alert(
    alert_id: int,
    alert_in: AlertUpdate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    for field, value in alert_in.model_dump(exclude_unset=True).items():
        setattr(alert, field, value)
    db.add(alert)
    db.commit()
    db.refresh(alert)
    return {"success": True, "data": alert, "error": None, "timestamp": alert.created_at}

@router.delete("/{alert_id}", response_model=dict)
async def delete_alert(
    alert_id: int,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    alert = db.query(Alert).filter(Alert.id == alert_id).first()
    if not alert:
        raise HTTPException(status_code=404, detail="Alert not found")
    db.delete(alert)
    db.commit()
    return {"success": True, "data": {"message": "Alert deleted"}, "error": None, "timestamp": datetime.utcnow()}
