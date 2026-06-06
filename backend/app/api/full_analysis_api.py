from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    HTTPException
)

from app.services.resume import (
    extract_pdf_text,
    extract_docx_text
)
from app.services.full_analysis_service import run_full_analysis

router = APIRouter()


@router.post("/full-analysis")
async def full_analysis(
    resume_file: UploadFile = File(...),
    jd_text: str = Form(...)
):
    """
    Master endpoint that runs complete ATS analysis.
    
    Accepts:
    - resume_file: PDF or DOCX file
    - jd_text: Job description as text
    
    Returns:
    {
        "parsed_resume": {...},
        "parsed_jd": {...},
        "ats_score": 85,
        "matched_skills": [...],
        "missing_skills": [...],
        "suggestions": [...],
        "review": {...}
    }
    """
    
    try:
        # Validate filename
        if not resume_file.filename:
            raise HTTPException(
                status_code=400,
                detail="Resume filename is missing"
            )
        
        # Validate extension
        allowed_extensions = (".pdf", ".docx")
        if not resume_file.filename.lower().endswith(allowed_extensions):
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are allowed"
            )
        
        # Validate JD text
        if not jd_text or not jd_text.strip():
            raise HTTPException(
                status_code=400,
                detail="Job description text is required"
            )
        
        # Read file
        content = await resume_file.read()
        
        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )
        
        # Extract text from resume
        try:
            if resume_file.filename.lower().endswith(".pdf"):
                resume_text = extract_pdf_text_from_bytes(content)
            else:
                resume_text = extract_docx_text_from_bytes(content)
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Text extraction failed: {str(e)}"
            )
        
        if not resume_text or not resume_text.strip():
            raise HTTPException(
                status_code=400,
                detail="No readable text found in resume document"
            )
        
        # Run full analysis
        try:
            result = run_full_analysis(resume_text, jd_text)
            return result
        except Exception as e:
            raise HTTPException(
                status_code=500,
                detail=f"Analysis failed: {str(e)}"
            )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )


def extract_pdf_text_from_bytes(content):
    """Extract text from PDF bytes."""
    import io
    from pypdf import PdfReader
    
    pdf_file = io.BytesIO(content)
    pdf_reader = PdfReader(pdf_file)
    text = ""
    
    for page in pdf_reader.pages:
        text += page.extract_text()
    
    return text


def extract_docx_text_from_bytes(content):
    """Extract text from DOCX bytes."""
    import io
    from docx import Document
    
    docx_file = io.BytesIO(content)
    doc = Document(docx_file)
    text = ""
    
    for para in doc.paragraphs:
        text += para.text + "\n"
    
    return text
