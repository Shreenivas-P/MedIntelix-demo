from typing import Optional

from pydantic import BaseModel


class ChatRequest(BaseModel):
    question: str
    report_id: Optional[int] = None
    conversation_history: list[dict] = []
