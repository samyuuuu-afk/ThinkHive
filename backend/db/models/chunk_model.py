from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field

class ChunkModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    doc_id: str
    org_id: str
    chunk_index: int
    text: str
    qdrant_id: str
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
