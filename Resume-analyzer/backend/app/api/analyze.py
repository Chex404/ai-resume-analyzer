import tempfile
import os
from fastapi import APIRouter, UploadFile, File, HTTPException, Form

from app.services.resume_service import analyze_resume

router = APIRouter()

@router.post("/analyze/")
async def analyze_resume_endpoint(
    file: UploadFile = File(...),
    job_description: str = Form(None)
    ):
    """
    Recieves a resume PDF, analyses it, and returns the structured data.
    """
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=415, detail="Only PDF files are supported.")
    
    try: 
        with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:

            content = await file.read()
            tmp.write(content)
            tmp_path = tmp.name

        analysis_result = analyze_resume(tmp_path, job_description)

        if analysis_result is None:
            raise HTTPException(status_code=400, detail="Could not process the provided PDF.")
            
        return analysis_result
        
    finally:
        if 'tmp_path' in locals():
            try: 
                os.unlink(tmp_path)
            except Exception:
                pass

    