from sqlmodel import SQLModel, Field, Relationship
from typing import Optional, List
from uuid import uuid4

class User(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    username: str = Field(index=True, nullable=False, unique=True)
    hashed_password: str

    reviews: List["Review"] = Relationship(back_populates="user")

class Book(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    title: str
    author: str
    description: Optional[str] = None

    reviews: List["Review"] = Relationship(back_populates="book")

class Review(SQLModel, table=True):
    id: str = Field(default_factory=lambda: str(uuid4()), primary_key=True)
    book_id: str = Field(foreign_key="book.id")
    user_id: str = Field(foreign_key="user.id")
    rating: int
    comment: Optional[str] = None

    user: Optional[User] = Relationship(back_populates="reviews")
    book: Optional[Book] = Relationship(back_populates="reviews")
