import { useState } from "react";
import { register, login, getBooks, addBook, getTopBooks, setToken } from "./api";
import BookList from "./components/BookList";
import AddBook from "./components/AddBook";
import TopBooks from "./components/TopBooks";

function App() {
  const [user, setUser] = useState(null);
  const [books, setBooks] = useState([]);
  const [topBooks, setTopBooks] = useState([]);

  const handleRegister = async () => {
    await register("alice", "pass123");
    alert("User registered!");
  };

  const handleLogin = async () => {
    const res = await login("alice", "pass123");
    setToken(res.data.access_token);
    setUser("alice");
    alert("Logged in!");
    loadBooks();
    loadTopBooks();
  };

  const loadBooks = async () => {
    const res = await getBooks();
    setBooks(res.data);
  };

  const loadTopBooks = async () => {
    const res = await getTopBooks();
    setTopBooks(res.data);
  };

  return (
    <div className="p-4">
      <h1 className="text-xl font-bold mb-4">📚 Book Review App</h1>
      {!user ? (
        <div className="space-x-2">
          <button className="bg-blue-500 text-white px-3 py-1 rounded" onClick={handleRegister}>
            Register
          </button>
          <button className="bg-green-500 text-white px-3 py-1 rounded" onClick={handleLogin}>
            Login
          </button>
        </div>
      ) : (
        <>
          <AddBook onAdded={loadBooks} />
          <BookList books={books} />
          <TopBooks books={topBooks} />
        </>
      )}
    </div>
  );
}

export default App;
