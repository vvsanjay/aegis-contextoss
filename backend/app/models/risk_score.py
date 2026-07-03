from sqlalchemy import Column, Integer, String, Float, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship

from app.database import Base

class RiskScore(Base):
    __tablename__ = "risk_scores"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    score_type = Column(String, index=True) # e.g., "geopolitical", "logistics"
    score = Column(Float)
    timestamp = Column(DateTime, default=func.now())

    project = relationship("Project", back_populates="risk_scores")
