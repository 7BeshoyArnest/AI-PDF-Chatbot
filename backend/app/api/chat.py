
from fastapi import APIRouter, HTTPException
from google.genai.errors import ServerError, ClientError

from app.models.chat import ChatRequest
from app.services.rag_service import answer_question

router = APIRouter(prefix="/chat", tags=["Chat"])


@router.get("/health")
def chat_health():
    return {"status": "Chat API is ready"}


@router.post("/")
def chat(request: ChatRequest):
    try:
        result = answer_question(
            question=request.question,
            conversation_history=request.conversation_history
        )

        return result

    except ClientError as e:
        print("GEMINI CLIENT ERROR:", repr(e))

        if getattr(e, "code", None) == 429:
            raise HTTPException(
                status_code=429,
                detail="Daily AI request limit reached. Please try again later."
            )

        raise HTTPException(
            status_code=502,
            detail="AI service request failed."
        )

    except ServerError as e:
        print("GEMINI SERVER ERROR:", repr(e))

        raise HTTPException(
            status_code=503,
            detail="AI service is temporarily unavailable. Please try again later."
        )

    except Exception as e:
        print("CHAT ERROR:", repr(e))

        raise HTTPException(
            status_code=500,
            detail="An internal server error occurred."
        )
