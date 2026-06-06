from pydantic import BaseModel, Field
from typing import List, Optional

class MessageAnalysisRequest(BaseModel):
    content: str
    sender: str
    timestamp: str
    package_name: str

class CallAnalysisRequest(BaseModel):
    caller_name: Optional[str] = "Unknown"
    caller_number: str
    call_duration: int
    timestamp: str
    notes: Optional[str] = ""

class AnalysisResponse(BaseModel):
    summary: str = Field(..., description="Concise summary (max 3 lines)")
    importance_score: int = Field(..., ge=0, le=100, description="0-100 importance score")
    category: str = Field(..., description="Emergency, Family, Business, Spam, Low priority")
    suggested_reply: Optional[str] = Field(None, description="Short, polite suggested reply")
