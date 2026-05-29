import os
from fastapi import APIRouter, UploadFile, File, HTTPException
from app.core.config import settings
from app.models.schemas import QuestionRequest, AskResponse
from app.services.ingestion import extract_and_chunk_pdf
from app.services.embedding import store_chunks_in_db
from app.services.retrieval import query_document_assistant

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):
    """
    Receives a PDF file via multipart form-data, saves it temporarily,
    runs the ingestion engine, and embeds it into ChromaDB.
    """
    # 1. Null-safety check: Ensure the file actually has a name
    if not file.filename:
        raise HTTPException(status_code=400, detail="Uploaded file has no valid filename.")
        
    # 2. Enforce that only PDF files are allowed
    # (Pylance is happy now because it knows filename is guaranteed to be a string here)
    if not file.filename.endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files are supported.")
        
    # 3. Establish the local path where we will write the file
    file_path = os.path.join(str(settings.UPLOAD_DIR), file.filename)
    
    # 4. Read the uploaded file stream and write it to local storage
    try:
        with open(file_path, "wb") as buffer:
            content = await file.read()
            buffer.write(content)
            
        # 5. Trigger Phase 1: Read the PDF and split it into chunks
        chunks = extract_and_chunk_pdf(file_path)
        
        # 6. Trigger Phase 2: Convert chunks to vectors and store in database
        store_chunks_in_db(chunks)
        
        return {"message": f"Successfully processed '{file.filename}'", "chunks_created": len(chunks)}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to process document: {str(e)}")


@router.post("/ask", response_model=AskResponse)
def ask_document(payload: QuestionRequest):
    """
    Receives a text question payload, conducts a semantic similarity search
    against the vector DB, and feeds it to Ollama for an answer.
    """
    try:
        # Trigger Phase 3: Search ChromaDB and query local Llama 3 via Ollama
        ai_answer = query_document_assistant(payload.question)
        
        return AskResponse(question=payload.question, answer=ai_answer)
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating answer: {str(e)}")