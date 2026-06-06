from fastapi import APIRouter
from pydantic import BaseModel

from app.agents.jd_parser_agent import parse_job_description

router = APIRouter()


class JDRequest(BaseModel):
    job_description: str


@router.post("/parse-jd")
async def parse_jd(request: JDRequest):

    parsed_jd = parse_job_description(
        request.job_description
    )

    return {
        "parsed_jd": parsed_jd
    }