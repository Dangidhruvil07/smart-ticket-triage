from pydantic import BaseModel,Field,ValidationError
from typing import Literal

class Triage(BaseModel):
    #filds go here
    category: Literal["billing", "shipping", "other"]
    priority: int = Field(ge=1, le=5)

class Ticket(BaseModel):
    id: int
    text: str
