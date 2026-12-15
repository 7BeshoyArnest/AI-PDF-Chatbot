from pydantic import BaseModel, Field


class ChatRequest(BaseModel):
    question: str = Field(
        ...,
        min_length=1,
        description="User's question"
    )

    conversation_history: str = Field(
        default="",
        description="Previous conversation context"
    )