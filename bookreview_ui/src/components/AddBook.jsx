import { useState } from "react";
import { addBook } from "../api";

function AddBook({ onAdded }) {
  const [title, setTitle] = useState("");
  const [author, setAuthor] = useState("");

  const handleSubmit = async (e) => {
    e.preventDefault();
    await addBook({ title, author, description: "" });
    setTitle(""); setAuthor("");
    onAdded();
  };

  return (
    <form onSubmit={handleSubmit} className="mt-4 space-x-2">
      <input className="border px-2" value={title} onChange={(e) => setTitle(e.target.value)} placeholder="Title" />
      <input className="border px-2" value={author} onChange={(e) => setAuthor(e.target.value)} placeholder="Author" />
      <button className="bg-purple-500 text-white px-3 py-1 rounded" type="submit">Add</button>
    </form>
  );
}

export default AddBook;
