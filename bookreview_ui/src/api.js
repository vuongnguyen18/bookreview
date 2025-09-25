import axios from "axios";

const API_URL = "http://localhost:8000"; // FastAPI backend

let token = null;

export const setToken = (t) => { token = t; };

const authHeaders = () => ({
  headers: { Authorization: `Bearer ${token}` }
});

export const register = (username, password) =>
  axios.post(`${API_URL}/users`, { username, password });

export const login = (username, password) =>
  axios.post(`${API_URL}/token`, { username, password });

export const getBooks = () => axios.get(`${API_URL}/books`);
export const addBook = (book) => axios.post(`${API_URL}/books`, book, authHeaders());
export const addReview = (bookId, review) =>
  axios.post(`${API_URL}/books/${bookId}/reviews`, review, authHeaders());
export const getTopBooks = () => axios.get(`${API_URL}/analytics/top-books`);
