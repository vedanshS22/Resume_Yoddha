import json

from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.resume_review_agent import (
    review_resume
)
from app.services.ats_scan_score import (
    calculate_ats_score
)
from app.services.resume_suggestion_service import (
    generate_suggestions
)

router = APIRouter()


class ReviewRequest(BaseModel):

    parsed_resume: dict

    parsed_jd: dict


@router.post("/review-resume")
async def review_resume_api(
    request: ReviewRequest
):

    result = review_resume(
        request.parsed_resume,
        request.parsed_jd
    )

    semantic_result = calculate_ats_score(
        request.parsed_resume,
        request.parsed_jd
    )

    suggestions = generate_suggestions(
        semantic_result["ats_score"],
        request.parsed_resume,
        request.parsed_jd
    )

    try:

        result = json.loads(
            result
        )

    except Exception:

        pass

    return {
        "review": result,
        "ats_score": semantic_result["ats_score"],
        "matched_skills": semantic_result["matched_skills"],
        "missing_skills": semantic_result["missing_skills"],
        "suggestions": suggestions
    }
