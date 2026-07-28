from datetime import datetime
from typing import Optional
from beanie import Document

from pydantic import  EmailStr, Field


class User(Document):

    # Keycloak Information
    keycloak_id: str
    username: str
    email: EmailStr
    first_name: Optional[str] = None
    last_name: Optional[str] = None

    # Application Information
    is_active: bool = True

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    class Config:
        populate_by_name = True