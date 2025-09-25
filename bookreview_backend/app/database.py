from sqlmodel import SQLModel, create_engine, Session
from .config import settings
import os

DATABASE_URL = os.getenv('DATABASE_URL', settings.DATABASE_URL)
# use a synchronous engine for simple demo; in production use async engine with databases or sqlalchemy async
engine = create_engine(DATABASE_URL, echo=False, connect_args={"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {})

def init_db():
    from .models import User, Book, Review
    SQLModel.metadata.create_all(engine)

def get_session():
    return Session(engine)
