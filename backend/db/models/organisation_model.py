from datetime import datetime
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field

class OrganisationModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    name: str
    domain: str
    industry: str  # tech | manufacturing | ecommerce
    plan: str = "free"
    is_active: bool = True
    feature_flags: Dict[str, bool] = {}
    settings: Dict[str, Any] = {}
    created_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True
