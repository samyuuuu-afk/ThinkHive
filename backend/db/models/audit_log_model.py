from datetime import datetime
from typing import Optional, Any, Dict
from pydantic import BaseModel, Field

class AuditLogModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    org_id: str
    user_id: str
    action: str
    resource_type: str
    resource_id: Optional[str] = None
    details: Dict[str, Any] = {}
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
