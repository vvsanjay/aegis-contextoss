from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, func
from sqlalchemy.orm import relationship

from app.database import Base

class IntentGraph(Base):
    __tablename__ = "intent_graphs"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    version = Column(Integer, default=1)
    graph_data = Column(Text) # Storing graph as JSON string or similar
    created_at = Column(DateTime, default=func.now())

    project = relationship("Project", backref="intent_graphs")
