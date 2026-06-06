from fastapi import APIRouter
from pydantic import BaseModel

from app.services.skill_match_service import (
    find_matching_skills,
    find_missing_skills
)

from app.services.ats_scan_score import (
    calculate_ats_score
)

router = APIRouter()


class ATSRequest(BaseModel):

    parsed_resume: dict

    parsed_jd: dict


@router.post("/ats-analysis")
async def ats_analysis(
    request: ATSRequest
):

    resume_skills = request.parsed_resume.get(
        "skills",
        []
    )

    jd_skills = request.parsed_jd.get(
        "required_skills",
        []
    ) or request.parsed_jd.get(
        "skills",
        []
    )

    matched_skills = find_matching_skills(
        resume_skills,
        jd_skills
    )

    missing_skills = find_missing_skills(
        resume_skills,
        jd_skills
    )

    ats_result = calculate_ats_score(
        {"skills": resume_skills},
        {"required_skills": jd_skills}
    )

    return {
        "ats_score": ats_result["ats_score"],
        "matched_skills": matched_skills,
        "missing_skills": missing_skills
    }
