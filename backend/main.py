from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from rag_engine import RAGChatbot
import shutil
import os

# Initialize FastAPI app
app = FastAPI(
    title="AI Customer Support Chatbot API",
    description="RAG-powered chatbot that answers questions from your documents",
    version="1.0.0"
)

# CORS middleware (allows frontend to connect)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize chatbot
chatbot = RAGChatbot()

# Create uploads folder
os.makedirs("uploads", exist_ok=True)


# Request/Response Models
class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str
    sources: list

class StatusResponse(BaseModel):
    status: str
    message: str


# API Endpoints
@app.get("/", response_model=StatusResponse)
def root():
    """Health check endpoint"""
    return StatusResponse(
        status="online",
        message="AI Customer Support Chatbot API is running!"
    )


@app.post("/upload", response_model=StatusResponse)
async def upload_document(file: UploadFile = File(...)):
    """Upload a document (PDF or TXT) to train the chatbot"""
    
    # Validate file type
    if not file.filename.endswith(('.pdf', '.txt')):
        raise HTTPException(
            status_code=400, 
            detail="Only PDF and TXT files are supported"
        )
    
    # Save file
    file_path = f"uploads/{file.filename}"
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    # Process document
    try:
        num_chunks = chatbot.add_documents(file_path)
        return StatusResponse(
            status="success",
            message=f"Document processed successfully! Created {num_chunks} chunks."
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/chat", response_model=AnswerResponse)
async def chat(request: QuestionRequest):
    """Ask a question about the uploaded documents"""
    
    if not chatbot.qa_chain:
        raise HTTPException(
            status_code=400,
            detail="No documents uploaded yet. Please upload a document first."
        )
    
    response = chatbot.chat(request.question)
    return AnswerResponse(
        answer=response["answer"],
        sources=response["sources"]
    )


@app.post("/clear", response_model=StatusResponse)
async def clear_history():
    """Clear conversation history"""
    chatbot.clear_memory()
    return StatusResponse(
        status="success",
        message="Conversation history cleared"
    )


# Run server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)