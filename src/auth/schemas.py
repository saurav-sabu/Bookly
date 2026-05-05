from pydantic import BaseModel, Field
from uuid import UUID
from datetime import datetime

class UserCreate(BaseModel):
    username: str = Field(max_length=8)
    email: str = Field(max_length=40)
    first_name: str = Field(max_length=25)
    last_name: str = Field(max_length=25)
    password: str = Field(min_length=6)

class UserResponse(BaseModel):
    uid: UUID
    username: str
    email: str
    first_name: str
    last_name: str
    password_hash: str = Field(exclude=True)
    is_verified: bool
    created_at: datetime
    updated_at: datetime

class UserLoginModel(BaseModel):
    email: str = Field(max_length=40)
    password: str = Field(min_length=6)