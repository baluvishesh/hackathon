from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Dict, List
from backend.app.services.assessment_service import calculate_riasec_score, map_skills_to_domain

router = APIRouter(
    prefix="/assessments",
    tags=["assessments"],
)

class AssessmentSubmission(BaseModel):
    answers: Dict[str, str] # Question ID -> Answer Value

class SkillAssessmentSubmission(BaseModel):
    skills: List[str]

@router.post("/riasec")
def submit_riasec(submission: AssessmentSubmission):
    score = calculate_riasec_score(submission.answers)
    # Ideally, save this to the database linked to a student
    return {"scores": score}

@router.post("/skills")
def submit_skills(submission: SkillAssessmentSubmission):
    domains = map_skills_to_domain(submission.skills)
    return {"suggested_domains": domains}
