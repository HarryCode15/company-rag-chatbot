
from fastapi import FastAPI, UploadFile, File, HTTPException
from pathlib import Path
from ingestion import extract_text
import shutil
from ingestion import extract_text, chunk_text
from embeddings import generate_embeddings
from vector_db import store_chunks
from pydantic import BaseModel
from rag import ask_question
from chat_history.history import create_conversation, save_message

from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(title="Company RAG Chatbot")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENT_DIR = BASE_DIR / "documents"

DOCUMENT_DIR.mkdir(exist_ok=True)

ALLOWED_EXTENSIONS = {".pdf", ".docx", ".txt"}

@app.get("/")
def home():
    return {"message": "Company RAG Chatbot API is running"}

@app.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    extension = Path(file.filename).suffix.lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(status_code=400, detail="Only PDF, DOCX and TXT files are supported")

    file_path = DOCUMENT_DIR / Path(file.filename).name

    try:
        with file_path.open("wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        extracted_text = extract_text(str(file_path))

        if not extracted_text.strip():
            raise ValueError("No readable text found in document")
        
        chunks = chunk_text(extracted_text)

        vectors = generate_embeddings(chunks)

        stored_count = store_chunks(
            chunks,
            vectors,
            file.filename
        )

        return {
            "filename": file.filename,
            "message": "Document processed and stored successfully",
            "characters_extracted": len(extracted_text),
            "total_chunks": len(chunks),
            "stored_chunks": stored_count
        }

    except Exception as e:
        if file_path.exists():
            file_path.unlink()

        raise HTTPException(status_code=500, detail=str(e))

    finally:
        await file.close()

class ChatRequest(BaseModel):
    question: str
    conversation_id: str | None = None



@app.post("/chat")
def chat(request: ChatRequest):

    try:
        conversation_id = request.conversation_id

        # Create a new conversation if no ID is provided
        if not conversation_id:
            conversation_id = create_conversation()

        # Generate RAG response
        result = ask_question(request.question)

        # Save conversation to Markdown
        save_message(
            conversation_id,
            request.question,
            result["answer"],
            result["sources"]
        )

        return {
            "conversation_id": conversation_id,
            "question": request.question,
            "answer": result["answer"],
            "sources": result["sources"]
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
