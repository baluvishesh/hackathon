from sqlalchemy import Column, Integer, String, Text, Float, JSON
from backend.app.database import Base

class Career(Base):
    __tablename__ = "careers"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True)
    description = Column(Text)
    average_salary = Column(Float)
    demand_level = Column(String) # High, Medium, Low
    required_skills = Column(JSON, default=list)
    related_courses = Column(JSON, default=list) # List of triggers/course_ids
