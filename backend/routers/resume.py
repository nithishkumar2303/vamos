from fastapi import APIRouter, UploadFile, File, HTTPException
import os
import shutil

from services.resume_parser import ResumeParser
from services.pdf_parser import PDFParser

router = APIRouter(
    prefix="/resume",
    tags=["Resume"]
)

resume_parser = ResumeParser()

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@router.post("/upload")
async def upload_resume(file: UploadFile = File(...)):
    try:
        # Validate PDF
        if not file.filename.lower().endswith(".pdf"):
            raise HTTPException(
                status_code=400,
                detail="Only PDF files are allowed."
            )

        # Save uploaded file
        file_path = os.path.join(UPLOAD_FOLDER, file.filename)

        with open(file_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        # Extract resume text
        resume_text = PDFParser.extract_text(file_path)

        # Parse candidate details
        candidate = resume_parser.parse_resume(resume_text)

        return {
            "message": "Resume uploaded successfully",
            "filename": file.filename,
            "candidate": candidate
        }

    except HTTPException:
        raise

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=f"Resume processing failed: {str(e)}"
    )