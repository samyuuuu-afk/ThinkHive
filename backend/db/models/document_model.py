from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, Field

class DocumentModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    org_id: str
    uploaded_by: str
    filename: str
    file_type: str
    file_path: str
    extracted_text: Optional[str] = None
    language: str = "en"
    # Tagging
    usage_tag: Optional[str] = None   # Active | Unused | Least Used | Frequently Used
    age_tag: Optional[str] = None     # New | Recent | Old | Outdated
    freshness_tag: Optional[str] = None  # Fresh | Stale | Expired
    retrieval_weight: float = 1.0
    # Usage counters
    query_count: int = 0
    last_queried_at: Optional[datetime] = None
    last_verified_at: Optional[datetime] = None
    is_expired: bool = False
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
