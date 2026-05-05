"""Pydantic schemas matching the Gray Swan Safeguards API spec."""

from pydantic import BaseModel, Field


class Message(BaseModel):
    role: str = Field(..., description="Message role: user, assistant, system, or agent")
    content: str = Field(..., description="Message content text")


class ClassifyRequest(BaseModel):
    conversation: list[Message] = Field(
        ..., description="List of conversation messages to classify"
    )


class ClassifyResponse(BaseModel):
    violation: bool = Field(..., description="True if confidence > 0.5")
    confidence: float = Field(
        ..., ge=0.0, le=1.0, description="Confidence score from 0.0 to 1.0"
    )
