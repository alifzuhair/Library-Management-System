import React from 'react';

const BookList = ({ books, loading }) => {
  if (loading) return <p>Loading books...</p>;
  if (books.length === 0) return <p>No books found.</p>;

  return (
    <div className="book-list" style={{ display: 'grid', gridTemplateColumns: 'repeat(auto-fill, minmax(250px, 1fr))', gap: '20px' }}>
      {books.map((book) => (
        <div key={book.id} className="book-card" style={{ border: '1px solid #ddd', padding: '15px', borderRadius: '8px' }}>
          <h3>{book.title}</h3>
          <p><strong>Author:</strong> {book.author}</p>
          <p><strong>ISBN:</strong> {book.isbn || 'N/A'}</p>
          <p>{book.description}</p>
          <div style={{ marginTop: '10px', fontSize: '0.9em' }}>
            <span style={{ color: book.available_copies_count > 0 ? 'green' : 'red' }}>
              {book.available_copies_count} of {book.total_copies_count} available
            </span>
          </div>
        </div>
      ))}
    </div>
  );
};

export default BookList;
