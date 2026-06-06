from fastapi import APIRouter
from pydantic import BaseModel

from app.services.vector_service import (
    store_resume_vectors
)
from app.services.ats_scan_score import (
    calculate_ats_score
)
from app.services.resume_suggestion_service import (
    generate_suggestions
)

router = APIRouter()


class AnalyzeRequest(BaseModel):

    resume_skills: list[str]
    resume_experience: list[str] = []
    resume_projects: list[str] = []
    resume_certifications: list[str] = []
    jd_skills: list[str]


@router.post("/analyze")
async def analyze_resume(
    request: AnalyzeRequest
):
    resume_data = {
        "skills": request.resume_skills,
        "experience": request.resume_experience,
        "projects": request.resume_projects,
        "certifications": request.resume_certifications
    }

    store_resume_vectors(
        resume_data
    )

    jd_data = {
        "required_skills": request.jd_skills
    }

    ats_result = calculate_ats_score(
        resume_data,
        jd_data
    )

    ats_score = ats_result["ats_score"]
    matched_skills = ats_result["matched_skills"]
    missing_skills = ats_result["missing_skills"]

    suggestions = generate_suggestions(
        ats_score,
        resume_data,
        jd_data
    )

    return {
        "ats_score": ats_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "suggestions": suggestions
    }
