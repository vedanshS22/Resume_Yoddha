import os
import uuid

from fastapi import (
    APIRouter,
    UploadFile,
    File,
    HTTPException
)

from app.agents.resume_parser_agent import parse_resume

from app.services.resume import (
    extract_pdf_text,
    extract_docx_text
)

router = APIRouter()

UPLOAD_FOLDER = "uploads"
MAX_FILE_SIZE = 5 * 1024 * 1024  # 5 MB

os.makedirs(
    UPLOAD_FOLDER,
    exist_ok=True
)


@router.post("/upload-resume")
async def upload_resume(
    resume: UploadFile = File(...)
):
    try:

        # ======================
        # Validate filename
        # ======================

        if not resume.filename:
            raise HTTPException(
                status_code=400,
                detail="Filename is missing"
            )

        # ======================
        # Validate extension
        # ======================

        allowed_extensions = (
            ".pdf",
            ".docx"
        )

        if not resume.filename.lower().endswith(
            allowed_extensions
        ):
            raise HTTPException(
                status_code=400,
                detail="Only PDF and DOCX files are allowed"
            )

        # ======================
        # Read file
        # ======================

        content = await resume.read()

        # ======================
        # Empty file
        # ======================

        if not content:
            raise HTTPException(
                status_code=400,
                detail="Uploaded file is empty"
            )

        # ======================
        # File size validation
        # ======================

        if len(content) > MAX_FILE_SIZE:
            raise HTTPException(
                status_code=400,
                detail="File size exceeds 5 MB limit"
            )

        # ======================
        # Unique filename
        # ======================

        unique_filename = (
            f"{uuid.uuid4()}_{resume.filename}"
        )

        file_path = os.path.join(
            UPLOAD_FOLDER,
            unique_filename
        )

        # ======================
        # Save file
        # ======================

        try:

            with open(
                file_path,
                "wb"
            ) as f:

                f.write(content)

        except PermissionError:

            raise HTTPException(
                status_code=500,
                detail="Permission denied while saving file"
            )

        except Exception as e:

            raise HTTPException(
                status_code=500,
                detail=f"Failed to save file: {str(e)}"
            )

        # ======================
        # Extract text
        # ======================

        try:

            if resume.filename.lower().endswith(
                ".pdf"
            ):

                text = extract_pdf_text(
                    file_path
                )

            else:

                text = extract_docx_text(
                    file_path
                )

        except Exception as e:

            raise HTTPException(
                status_code=500,
                detail=f"Text extraction failed: {str(e)}"
            )

        # ======================
        # Empty extracted text
        # ======================

        if not text or not text.strip():

            raise HTTPException(
                status_code=400,
                detail="No readable text found in document"
            )

        # ======================
        # Parse Resume (Groq)
        # ======================

        try:

            parsed_resume = parse_resume(
                text
            )

        except Exception as e:

            raise HTTPException(
                status_code=500,
                detail=f"Resume parsing failed: {str(e)}"
            )

        # ======================
        # Validate parsed result
        # ======================

        if not parsed_resume:

            raise HTTPException(
                status_code=500,
                detail="Parser returned empty response"
            )

        return {
            "success": True,
            "filename": resume.filename,
            "stored_filename": unique_filename,
            "parsed_resume": parsed_resume
        }

    except HTTPException:
        raise

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=f"Unexpected error: {str(e)}"
        )