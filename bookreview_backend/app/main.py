from fastapi import FastAPI, Depends, HTTPException, status
from . import crud, models, schemas, database, auth
from .schemas import UserCreate, BookCreate, ReviewCreate, Token
from fastapi.security import OAuth2PasswordBearer
from prometheus_fastapi_instrumentator import Instrumentator

app = FastAPI(title="Book Review API")
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="token")

Instrumentator().instrument(app).expose(app, include_in_schema=False, should_gzip=True)

@app.on_event('startup')
def on_startup():
    database.init_db()

@app.post('/users', response_model=schemas.UserRead, status_code=201)
def register_user(u: UserCreate):
    user = crud.create_user(u.username, u.password)
    return schemas.UserRead(id=user.id, username=user.username)

@app.post('/token', response_model=Token)
def login(form_data: UserCreate):
    token = crud.authenticate_user(form_data.username, form_data.password)
    if not token:
        raise HTTPException(status_code=401, detail='Invalid credentials')
    return {'access_token': token, 'token_type': 'bearer'}

def get_current_user(token: str = Depends(oauth2_scheme)):
    data = auth.decode_access_token(token)
    if not data or not data.user_id:
        raise HTTPException(status_code=401, detail='Invalid token')
    return data

@app.post('/books', response_model=schemas.BookRead, status_code=201)
def create_book(b: BookCreate, current_user = Depends(get_current_user)):
    book = crud.create_book(b)
    return book

@app.get('/books', response_model=list[schemas.BookRead])
def read_books():
    return crud.list_books()

@app.get('/books/{book_id}', response_model=schemas.BookRead)
def read_book(book_id: str):
    book = crud.get_book(book_id)
    if not book: raise HTTPException(status_code=404, detail='Not found')
    return book

@app.put('/books/{book_id}', response_model=schemas.BookRead)
def update_book(book_id: str, b: BookCreate, current_user = Depends(get_current_user)):
    book = crud.update_book(book_id, b)
    if not book: raise HTTPException(status_code=404, detail='Not found')
    return book

@app.delete('/books/{book_id}', status_code=204)
def delete_book(book_id: str, current_user = Depends(get_current_user)):
    crud.delete_book(book_id)
    return

@app.post('/books/{book_id}/reviews', response_model=schemas.ReviewRead, status_code=201)
def add_review(book_id: str, r: ReviewCreate, current_user = Depends(get_current_user)):
    review = crud.add_review(book_id, current_user.user_id, r)
    if not review: raise HTTPException(status_code=404, detail='Book not found')
    return review

@app.get('/books/{book_id}/reviews', response_model=list[schemas.ReviewRead])
def get_reviews(book_id: str):
    return crud.list_reviews(book_id)

@app.get('/analytics/top-books', status_code=200)
def analytics_top_books(limit: int = 5):
    return crud.top_books(limit)
