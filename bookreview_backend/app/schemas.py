from pydantic import BaseModel
from typing import Optional, List

class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"

class TokenData(BaseModel):
    username: Optional[str] = None
    user_id: Optional[str] = None

class UserCreate(BaseModel):
    username: str
    password: str

class UserRead(BaseModel):
    id: str
    username: str

class BookCreate(BaseModel):
    title: str
    author: str
    description: Optional[str] = None

class BookRead(BaseModel):
    id: str
    title: str
    author: str
    description: Optional[str]

class ReviewCreate(BaseModel):
    rating: int
    comment: Optional[str] = None

class ReviewRead(BaseModel):
    id: str
    book_id: str
    user_id: str
    rating: int
    comment: Optional[str]
