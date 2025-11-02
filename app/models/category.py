from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    icon = Column(String)
    color = Column(String)
    user_id = Column(Integer, ForeignKey("users.id"))
    state = Column(String, default="active")
    created_at = Column(DateTime, default=datetime.utcnow)

user = relationship("User", back_populates="categories")
expenses = relationship("Expense", back_populates="category")
budgets = relationship("Budget", back_populates="category")
insights = relationship("Insight", back_populates="category")