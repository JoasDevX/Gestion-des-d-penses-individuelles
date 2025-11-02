from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    action = Column(String)  # 'create', 'update', 'delete', etc.
    target_id = Column(Integer)
    target_type = Column(String)  # 'expense', 'budget', etc.
    state = Column(String, default="logged")  # 'logged', 'ignored', 'deleted'
    timestamp = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="history")