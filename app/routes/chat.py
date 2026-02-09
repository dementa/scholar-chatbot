from fastapi import APIRouter
from app.schemas.chat import ChatRequest
from app.services.chatbot import SchoolChatbot

router = APIRouter()
chatbot = SchoolChatbot()

@router.post("/chat")
def chat(request: ChatRequest):
    answer = chatbot.ask(request.question)
    return {"answer": answer}
