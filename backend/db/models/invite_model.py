from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class InviteModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    org_id: str
    invited_by: str
    email: str
    role: str = "viewer"
    token: str
    is_used: bool = False
    expires_at: datetime
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
