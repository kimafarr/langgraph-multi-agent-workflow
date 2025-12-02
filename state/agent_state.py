from pydantic import BaseModel
from typing import Optional

class AgentState(BaseModel):
    input_text: str
    plan: Optional[str] = None
    draft_output: Optional[str] = None
    reviewer_comment: Optional[str] = None
    final_output: Optional[str] = None
    score: Optional[float] = None
    status: Optional[str] = None