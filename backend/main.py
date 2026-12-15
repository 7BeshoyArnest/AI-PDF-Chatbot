
from fastapi import FastAPI
from app.api.chat import router as chat_router
from app.api.documents import router as documents_router

app = FastAPI(
    title="AI PDF Chatbot",
    description="AI-powered chatbot with PDF-based RAG",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "AI PDF Chatbot API is running!"
    }


app.include_router(chat_router)
app.include_router(documents_router)
