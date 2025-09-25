import pytest
from fastapi.testclient import TestClient
from app.main import app
from app import database, crud

client = TestClient(app)

def test_register_and_login():
    # register
    r = client.post('/users', json={'username':'alice', 'password':'pass123'})
    assert r.status_code == 201
    # login (token)
    r = client.post('/token', json={'username':'alice','password':'pass123'})
    assert r.status_code == 200
    data = r.json()
    assert 'access_token' in data

def test_book_lifecycle():
    # register/login
    client.post('/users', json={'username':'bob','password':'passbob'})
    r = client.post('/token', json={'username':'bob','password':'passbob'})
    token = r.json()['access_token']
    headers = {'Authorization': f'Bearer {token}'}
    # create
    r = client.post('/books', json={'title':'1984','author':'Orwell','description':'Dystopia'}, headers=headers)
    assert r.status_code == 201
    book = r.json()
    # get list
    r = client.get('/books')
    assert r.status_code == 200
    # post review
    r2 = client.post(f"/books/{book['id']}/reviews", json={'rating':5,'comment':'Great'}, headers=headers)
    assert r2.status_code == 201
    # analytics
    r3 = client.get('/analytics/top-books')
    assert r3.status_code == 200
