
from fastapi import FastAPI
from pydantic import BaseModel

from backend.rag import get_rag_answer

app = FastAPI(
    title="PDF RAG Chatbot API",
    description="API for asking questions about PDF documents",
    version="1.0.0"
)


class ChatRequest(BaseModel):
    question: str


@app.get("/")
def home():
    return {
        "message": "Welcome to the PDF RAG Chatbot API"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.post("/chat")
def chat(request: ChatRequest):

    answer, sources = get_rag_answer(request.question)

    return {
        "question": request.question,
        "answer": answer,
        "sources": sources
    }
