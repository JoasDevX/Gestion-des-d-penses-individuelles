from sqlalchemy import Column, Integer, String, DateTime
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, nullable=False, index=True)
    password_hash = Column(String, nullable=False)
    currency = Column(String, default="EUR")
    photo_url = Column(String, nullable=True)
    role = Column(String, default="user")
    state = Column(String, default="active")
    created_at = Column(DateTime, default=datetime.utcnow)

user = relationship("User", back_populates="categories")
expenses = relationship("Expense", back_populates="category")
budgets = relationship("Budget", back_populates="category")
insights = relationship("Insight", back_populates="category")
