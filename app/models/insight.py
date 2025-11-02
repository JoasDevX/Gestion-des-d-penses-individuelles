from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Insight(Base):
    __tablename__ = "insights"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    suggestion = Column(String)
    category_id = Column(Integer, ForeignKey("categories.id"))
    relevance_score = Column(Float)
    state = Column(String, default="new")  # 'new', 'accepted', 'dismissed'
    created_at = Column(DateTime, default=datetime.utcnow)

user = relationship("User", back_populates="insights")
category = relationship("Category", back_populates="insights")
