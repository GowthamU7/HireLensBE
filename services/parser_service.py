import fitz
from docx import Document
from fastapi import UploadFile, HTTPException
from io import BytesIO


async def extract_text_from_file(file: UploadFile) -> str:
    content = await file.read()
    filename = file.filename.lower()

    if filename.endswith(".pdf"):
        return extract_text_from_pdf(content)
    elif filename.endswith(".docx"):
        return extract_text_from_docx(content)
    else:
        raise HTTPException(status_code=400, detail="Only PDF and DOCX files are supported")


def extract_text_from_pdf(content: bytes) -> str:
    text = ""
    pdf_stream = BytesIO(content)
    pdf_document = fitz.open(stream=pdf_stream, filetype="pdf")

    for page in pdf_document:
        text += page.get_text()

    return text.strip()


def extract_text_from_docx(content: bytes) -> str:
    doc_stream = BytesIO(content)
    document = Document(doc_stream)
    text = "\n".join([para.text for para in document.paragraphs])
    return text.strip()