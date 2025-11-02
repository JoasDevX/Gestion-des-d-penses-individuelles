from sqlalchemy import Column, Integer, Float, String, DateTime, Date, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Expense(Base):
    __tablename__ = "expenses"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    category_id = Column(Integer, ForeignKey("categories.id"))
    amount = Column(Float, nullable=False)
    description = Column(String)
    date = Column(Date, nullable=False)
    state = Column(String, default="valid")
    created_at = Column(DateTime, default=datetime.utcnow)

user = relationship("User", back_populates="expenses")
category = relationship("Category", back_populates="expenses")