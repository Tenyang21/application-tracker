from sqlalchemy import Column, Integer, String, Text, Date, DateTime, ForeignKey, func
from app.db import Base

class Application(Base):
    __tablename__ = "applications"
    
    id = Column(Integer, primary_key=True)
    #this user_id same as id from user table 
    user_id = Column(Integer, ForeignKey("users.id"), index=True, nullable=False)
    company_name = Column(String, nullable=False)
    position = Column(String)
    date_applied = Column(Date)
    status = Column(String, nullable=False, default="applied")
    incoming_phone = Column(Datetime)
    incoming_interview = Column(DateTime)
    notes = Column(String)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
