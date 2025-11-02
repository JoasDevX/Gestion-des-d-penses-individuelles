from sqlalchemy import Column, Integer, String, Boolean, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    message = Column(String)
    type = Column(String)  # 'budget', 'reminder', etc.
    read = Column(Boolean, default=False)
    state = Column(String, default="unread")  # 'unread', 'read', 'archived'
    created_at = Column(DateTime, default=datetime.utcnow)