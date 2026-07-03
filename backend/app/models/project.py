from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, func
from sqlalchemy.orm import relationship

from app.database import Base

class Project(Base):
    __tablename__ = "projects"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(String)
    owner_id = Column(Integer, ForeignKey("users.id"))
    created_at = Column(DateTime, default=func.now())
    updated_at = Column(DateTime, default=func.now(), onupdate=func.now())

    owner = relationship("User", back_populates="projects")
    drift_events = relationship("DriftEvent", back_populates="project")
    supply_nodes = relationship("SupplyNode", back_populates="project")
    risk_scores = relationship("RiskScore", back_populates="project")
    alerts = relationship("Alert", back_populates="project")
