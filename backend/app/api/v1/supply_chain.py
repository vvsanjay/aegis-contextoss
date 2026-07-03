from typing import Any, List
from datetime import datetime

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api import deps
from app.models.supply_node import SupplyNode
from app.schemas.supply_chain import SupplyNodeCreate, SupplyNodeUpdate, RiskScoreCreate
from app.services.supply_chain_service import SupplyChainService

router = APIRouter()

@router.post("/nodes/", response_model=dict)
async def create_supply_node(
    node_in: SupplyNodeCreate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    node = SupplyNode(**node_in.model_dump())
    db.add(node)
    db.commit()
    db.refresh(node)
    return {"success": True, "data": node, "error": None, "timestamp": node.created_at}

@router.get("/nodes/{project_id}", response_model=dict)
async def get_supply_nodes_for_project(
    project_id: int,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    nodes = db.query(SupplyNode).filter(SupplyNode.project_id == project_id).all()
    return {"success": True, "data": nodes, "error": None, "timestamp": datetime.utcnow()}

@router.put("/nodes/{node_id}", response_model=dict)
async def update_supply_node(
    node_id: int,
    node_in: SupplyNodeUpdate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    node = db.query(SupplyNode).filter(SupplyNode.id == node_id).first()
    if not node:
        raise HTTPException(status_code=404, detail="Supply node not found")
    for field, value in node_in.model_dump(exclude_unset=True).items():
        setattr(node, field, value)
    db.add(node)
    db.commit()
    db.refresh(node)
    return {"success": True, "data": node, "error": None, "timestamp": node.updated_at}

@router.post("/risk-score/", response_model=dict)
async def create_risk_score(
    risk_score_in: RiskScoreCreate,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    # This endpoint would typically be called by an AI agent or internal service
    # For now, allowing direct creation
    risk_score = RiskScore(**risk_score_in.model_dump())
    db.add(risk_score)
    db.commit()
    db.refresh(risk_score)
    return {"success": True, "data": risk_score, "error": None, "timestamp": risk_score.timestamp}

@router.get("/risk-score/{project_id}", response_model=dict)
async def get_risk_scores_for_project(
    project_id: int,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    risk_scores = db.query(RiskScore).filter(RiskScore.project_id == project_id).order_by(RiskScore.timestamp.desc()).all()
    return {"success": True, "data": risk_scores, "error": None, "timestamp": datetime.utcnow()}

@router.post("/graph/{project_id}", response_model=dict)
async def build_supply_chain_graph(
    project_id: int,
    supplier_data: List[dict],
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    service = SupplyChainService()
    graph = service.build_node_graph(supplier_data)
    # In a real application, you might store the graph or its representation
    # For now, just return a confirmation
    return {"success": True, "data": {"message": f"Graph built with {graph.number_of_nodes()} nodes"}, "error": None, "timestamp": datetime.utcnow()}

@router.get("/vulnerabilities/{project_id}", response_model=dict)
async def get_critical_vulnerabilities(
    project_id: int,
    db: Session = Depends(deps.get_db),
    current_user: Any = Depends(deps.get_current_user)
) -> Any:
    service = SupplyChainService()
    # This would require fetching nodes and building a graph first
    nodes = db.query(SupplyNode).filter(SupplyNode.project_id == project_id).all()
    supplier_data = [{
        "id": node.id,
        "name": node.name,
        "category": node.category,
        "location": node.location,
        "risk_score": node.risk_score,
        "project_id": node.project_id
    } for node in nodes]
    graph = service.build_node_graph(supplier_data)
    vulnerabilities = service.find_critical_path_vulnerabilities(graph)
    return {"success": True, "data": vulnerabilities, "error": None, "timestamp": datetime.utcnow()}
