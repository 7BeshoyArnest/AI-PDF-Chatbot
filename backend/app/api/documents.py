
import uuid
import traceback

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.pdf_service import extract_pdf_text
from app.services.chunking_service import split_text_into_chunks
from app.services.vector_service import add_document_chunks

router = APIRouter(
    prefix="/documents",
    tags=["Documents"]
)


@router.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    pdf_bytes = await file.read()

    if not pdf_bytes.startswith(b"%PDF-"):
        raise HTTPException(
            status_code=400,
            detail="Invalid PDF file."
        )

    try:
        extracted_text, page_count = extract_pdf_text(pdf_bytes)
    except Exception:
        raise HTTPException(
            status_code=400,
            detail="Could not process this PDF file."
        )

    if not extracted_text.strip():
        raise HTTPException(
            status_code=400,
            detail="No readable text found in this PDF."
        )

    chunks = split_text_into_chunks(extracted_text)

    document_id = str(uuid.uuid4())

    try:
        add_document_chunks(
            document_id=document_id,
            filename=file.filename,
            chunks=chunks
        )
    except Exception as e:
        print("CHROMADB ERROR:", repr(e))
        traceback.print_exc()

        raise HTTPException(
            status_code=500,
            detail="Could not store PDF content."
        )

    return {
        "document_id": document_id,
        "filename": file.filename,
        "pages": page_count,
        "chunks_stored": len(chunks),
        "message": "PDF uploaded and indexed successfully."
    }
