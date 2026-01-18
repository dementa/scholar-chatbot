from fastapi import APIRouter
from app.schemas.chat import ChatRequest

router = APIRouter()

@router.post("/chat")
def chat(request: ChatRequest):
    return {
        "question": request.question,
        "answer": "This is a test response. AI coming soon."
    }
