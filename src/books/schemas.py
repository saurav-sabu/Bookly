from pydantic import BaseModel
from uuid import UUID
from datetime import datetime, date


class Books(BaseModel):
    uid: UUID
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str
    created_at: datetime
    updated_at: datetime

class BookCreate(BaseModel):
    title: str
    author: str
    publisher: str
    published_date: date
    page_count: int
    language: str

class BooksUpdate(BaseModel):
    title: str
    author: str
    publisher: str
    page_count: int
    language: str