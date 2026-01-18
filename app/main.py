from fastapi import FastAPI
from app.routes.chat import router as chat_router

app = FastAPI(
    title="Uganda School Chatbot API",
    description="Answers questions about schools in Uganda",
    version="1.0.0"
)

app.include_router(chat_router, prefix="/api")
