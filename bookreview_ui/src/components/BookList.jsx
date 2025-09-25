function BookList({ books }) {
  return (
    <div>
      <h2 className="text-lg font-semibold mt-4">All Books</h2>
      <ul className="list-disc ml-5">
        {books.map((b) => (
          <li key={b.id}>{b.title} — {b.author}</li>
        ))}
      </ul>
    </div>
  );
}

export default BookList;
