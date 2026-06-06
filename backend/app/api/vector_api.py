from fastapi import APIRouter

from app.services.vector_service import (
    store_resume_vectors,
    search_resume_chunks
)

router = APIRouter()


@router.post("/vector-test")
async def vector_test():

    try:
        sample_resume = {
            "skills": [
                "Python",
                "FastAPI",
                "LangChain",
                "Machine Learning"
            ],
            "experience": [
                "Built REST APIs with FastAPI and deployed ML models.",
                "Developed NLP pipelines for resume parsing and document search."
            ]
        }

        store_resume_vectors(
            sample_resume
        )

        result = search_resume_chunks(
            "LLM applications",
            n_results=3
        )

        return {
            "vector_test": result
        }

    except Exception as e:
        return {
            "error": str(e)
        }
    