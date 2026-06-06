from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ats_scan_score import (
    calculate_ats_score
)

router = APIRouter()


class ATSRequest(BaseModel):

    resume_data: dict
    jd_data: dict


@router.post("/ats-score")
async def ats_score(
    request: ATSRequest
):

    result = calculate_ats_score(
        request.resume_data,
        request.jd_data
    )

    return result