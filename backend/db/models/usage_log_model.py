from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class UsageLogModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    doc_id: str
    org_id: str
    user_id: str
    query: str
    queried_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
