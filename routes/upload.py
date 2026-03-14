from fastapi import APIRouter, File, UploadFile, HTTPException
from services.parser_service import extract_text_from_file

router = APIRouter(tags=["Upload"])


@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    if not file.filename:
        raise HTTPException(status_code=400, detail="No file uploaded")

    extracted_text = await extract_text_from_file(file)

    return {
        "filename": file.filename,
        "extracted_text": extracted_text
    }