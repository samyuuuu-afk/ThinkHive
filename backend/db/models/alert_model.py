from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class AlertModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    org_id: str
    title: str
    message: str
    severity: str = "info"   # info | warning | critical
    source: str = "system"
    is_read: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
