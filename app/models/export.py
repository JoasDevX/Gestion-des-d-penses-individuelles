from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from sqlalchemy.orm import relationship
from app.core.database import Base
from datetime import datetime

class Export(Base):
    __tablename__ = "exports"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"))
    format = Column(String)  # 'csv', 'excel', 'pdf'
    file_url = Column(String)
    state = Column(String, default="ready")  # 'ready', 'processing', 'failed'
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="exports")
