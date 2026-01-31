from sqlalchemy import Column, Integer, String, Text, JSON
from backend.app.database import Base

class Student(Base):
    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    email = Column(String, unique=True, index=True)
    # Storing simple lists as JSON for MVP to avoid complex many-to-many relationships initially if not needed
    interests = Column(JSON, default=list) # e.g. ["Coding", "Design"]
    skills = Column(JSON, default=list)    # e.g. ["Python", "Communication"]
    goals = Column(Text, nullable=True)
    
    # We can expand relationships later
