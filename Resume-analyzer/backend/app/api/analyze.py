import tempfile
import os
from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.resume_parser import analyze_resume

router = APIRouter()

@router.post("/analyze/")
async def analyze_resume_endpoint(file: UploadFile = File(...)):
    """
    Recieves a reme PDF, analyses it, and returns the structured data.
    """

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:

        content = await file.read()
        tmp.write(content)
        tmp_path = tmp.name

    try:
        analysis_result = analyze_resume(tmp_path)

        if analysis_result is None:
            raise HTTPException(status_code=400, detail="Could not process the provided PDF.")
        
        return analysis_result
    
    finally:
        os.unlink(tmp_path)

    