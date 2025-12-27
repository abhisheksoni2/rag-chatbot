from pydantic import BaseModel, Field
from typing import Literal


class ChatRequest(BaseModel):
    session_id: str
    message: str


class StatusEvent(BaseModel):
    step: Literal["analyzing", "searching", "generating", "done", "error"]
    detail: str | None = None


class ParsedDocument(BaseModel):
    text: str = Field(min_length=1)
    pages: int
