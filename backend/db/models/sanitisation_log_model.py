from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

class SanitisationLogModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    doc_id: str
    org_id: str
    pii_found: List[str] = []
    salary_masked: bool = False
    signature_removed: bool = False
    rules_applied: List[str] = []
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
