from sqlalchemy import Column, Integer, String, ForeignKey, DateTime, Text, func
from sqlalchemy.orm import relationship

from app.database import Base

class ConsortiumEntry(Base):
    __tablename__ = "consortium_entries"

    id = Column(Integer, primary_key=True, index=True)
    project_id = Column(Integer, ForeignKey("projects.id"))
    entry_data = Column(Text) # Encrypted or blind MPC data
    created_at = Column(DateTime, default=func.now())

    project = relationship("Project", backref="consortium_entries")
