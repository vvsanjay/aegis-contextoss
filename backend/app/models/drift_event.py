from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, Text, func
from sqlalchemy.orm import relationship

from app.database import Base

class DriftEvent(Base):
    __tablename__ = "drift_events"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    score = Column(Float, index=True)
    classification = Column(String, index=True) # none, low, medium, high
    evidence_snippets = Column(Text) # JSON string of snippets
    created_at = Column(DateTime, default=func.now())

    project = relationship("Project", back_populates="drift_events")
