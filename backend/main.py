from pathlib import Path
import sys

ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from fastapi import FastAPI

from app.api.test_api import router as test_router
from app.api.resume_api import router as resume_router
from app.api.jd_api import router as jd_router
from app.api.vector_api import router as vector_router
from app.api.ats_api import router as ats_router
from app.api.review_api import router as review_router
from app.api.analyze_api import router as analyze_router
from app.api.ats_score_api import router as ats_score_router
from app.api.full_analysis_api import router as full_analysis_router

app = FastAPI(
    title="ATS Scanner",
    version="1.0.0"
)

app.include_router(test_router)
app.include_router(resume_router)


@app.get("/")
def home():
    return {
        "message": "ATS Scanner Running"
    }


app.include_router(jd_router)

app.include_router(
    ats_router
)

app.include_router(
    vector_router
)

app.include_router(
    analyze_router
)

app.include_router(
    ats_score_router
)

app.include_router(
    review_router
)

app.include_router(
    full_analysis_router
)

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
