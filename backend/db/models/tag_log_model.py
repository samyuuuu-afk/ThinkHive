from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class TagLogModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    doc_id: str
    org_id: str
    field: str   # usage_tag | age_tag | freshness_tag | retrieval_weight
    old_value: Optional[str] = None
    new_value: str
    changed_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
