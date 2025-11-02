from sqlalchemy import Column, Integer, Float, Boolean, DateTime, ForeignKey, String
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Budget(Base):
    __tablename__ = "budgets"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))
    amount_limit = Column(Float, nullable=False)
    month = Column(Integer)
    year = Column(Integer)
    alert_triggered = Column(Boolean, default=False)
    state = Column(String, default="active")
    created_at = Column(DateTime, default=datetime.utcnow)

user = relationship("User", back_populates="budgets")
category = relationship("Category", back_populates="budgets")