from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field
from bson import ObjectId

class UserModel(BaseModel):
    id: Optional[str] = Field(default=None, alias="_id")
    email: str
    hashed_password: str
    full_name: str
    org_id: str
    role: str = "viewer"
    is_active: bool = True
    created_at: datetime = Field(default_factory=datetime.utcnow)
    last_login: Optional[datetime] = None

    class Config:
        populate_by_name = True
        arbitrary_types_allowed = True
