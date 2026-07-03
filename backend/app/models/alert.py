from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, Boolean, func
from sqlalchemy.orm import relationship

from app.database import Base

class Alert(Base):
    __tablename__ = "alerts"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    title = Column(String)
    description = Column(Text)
    severity = Column(String) # e.g., "low", "medium", "high", "critical"
    is_read = Column(Boolean, default=False)
    created_at = Column(DateTime, default=func.now())

    project = relationship("Project", back_populates="alerts")
