function TopBooks({ books }) {
  return (
    <div>
      <h2 className="text-lg font-semibold mt-4">⭐ Top Rated Books</h2>
      <ol className="list-decimal ml-5">
        {books.map((b, i) => (
          <li key={i}>{b.title} — avg rating {b.avg_rating?.toFixed(1) || "N/A"}</li>
        ))}
      </ol>
    </div>
  );
}

export default TopBooks;
