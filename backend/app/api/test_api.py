from fastapi import APIRouter
from app.services.groq_service import llm

router = APIRouter()

@router.get("/test-llm")
def test_llm():

    response = llm.invoke(
        "Say ATS Scanner Ready"
    )

    return {
        "response": response.content
    }