from sqlalchemy import Column, Integer, String, Text, Float
from backend.app.database import Base

class Course(Base):
    __tablename__ = "courses"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)
    code = Column(String, unique=True, index=True)
    description = Column(Text)
    difficulty_level = Column(String) # Beginner, Intermediate, Advanced
    domain = Column(String) # e.g. "Computer Science", "Arts"
