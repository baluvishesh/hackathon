from pydantic import BaseModel, EmailStr
from typing import List, Optional

class StudentBase(BaseModel):
    name: str
    email: EmailStr
    interests: List[str] = []
    skills: List[str] = []
    goals: Optional[str] = None

class StudentCreate(StudentBase):
    pass

class StudentResponse(StudentBase):
    id: int

    class Config:
        from_attributes = True
