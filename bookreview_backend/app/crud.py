from .models import User, Book, Review
from .database import get_session
from .auth import get_password_hash, verify_password, create_access_token
from typing import List, Optional
from sqlmodel import select, Session
from .schemas import UserCreate, BookCreate, ReviewCreate

def create_user(username: str, password: str) -> User:
    with get_session() as session:
        user = User(username=username, hashed_password=get_password_hash(password))
        session.add(user)
        session.commit()
        session.refresh(user)
        return user

def authenticate_user(username: str, password: str):
    with get_session() as session:
        statement = select(User).where(User.username == username)
        user = session.exec(statement).first()
        if not user: return None
        if not verify_password(password, user.hashed_password): return None
        token = create_access_token({"username": user.username, "user_id": user.id})
        return token

def create_book(b: BookCreate):
    with get_session() as session:
        book = Book(**b.dict())
        session.add(book)
        session.commit()
        session.refresh(book)
        return book

def list_books() -> List[Book]:
    with get_session() as session:
        statement = select(Book)
        return session.exec(statement).all()

def get_book(book_id: str) -> Optional[Book]:
    with get_session() as session:
        return session.get(Book, book_id)

def update_book(book_id: str, b: BookCreate):
    with get_session() as session:
        book = session.get(Book, book_id)
        if not book: return None
        book.title = b.title; book.author = b.author; book.description = b.description
        session.add(book); session.commit(); session.refresh(book)
        return book

def delete_book(book_id: str):
    with get_session() as session:
        book = session.get(Book, book_id)
        if book:
            session.delete(book); session.commit()

def add_review(book_id: str, user_id: str, r: ReviewCreate):
    with get_session() as session:
        book = session.get(Book, book_id)
        if not book:
            return None
        review = Review(book_id=book_id, user_id=user_id, rating=r.rating, comment=r.comment)
        session.add(review); session.commit(); session.refresh(review)
        return review

def list_reviews(book_id: str):
    with get_session() as session:
        statement = select(Review).where(Review.book_id == book_id)
        return session.exec(statement).all()

def top_books(limit: int = 5):
    # simple avg calculation using SQL
    from sqlalchemy import func, desc
    from sqlmodel import Session, select
    with get_session() as session:
        stmt = select(Book.id, Book.title, Book.author, func.avg(Review.rating).label('avg_rating'), func.count(Review.id).label('review_count')).join(Review, isouter=True).group_by(Book.id).order_by(desc('avg_rating')).limit(limit)
        res = session.exec(stmt).all()
        return [dict(r) for r in res]
