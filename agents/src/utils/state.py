from typing import Any, Dict, List, Optional
from pydantic import BaseModel
from datetime import datetime

class AgentState(BaseModel):
    """Shared state for LangGraph agents"""
    project_id: int
    baseline_text: str
    current_text: str
    drift_score: Optional[float] = None
    drift_classification: Optional[str] = None
    supply_nodes: List[Dict[str, Any]] = []
    risk_assessment: Optional[Dict[str, Any]] = None
    intent_graph: Optional[Dict[str, Any]] = None
    alerts: List[Dict[str, Any]] = []
    messages: List[str] = []
    timestamp: datetime = None

    def __init__(self, **data):
        super().__init__(**data)
        if self.timestamp is None:
            self.timestamp = datetime.utcnow()

    def add_message(self, message: str):
        """Add a message to the state"""
        self.messages.append(f"[{self.timestamp.isoformat()}] {message}")

    def to_dict(self) -> Dict[str, Any]:
        """Convert state to dictionary"""
        return self.model_dump(mode='python')
