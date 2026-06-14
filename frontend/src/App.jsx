import { useState, useEffect } from 'react'
import SearchBar from './components/SearchBar'
import BookList from './components/BookList'
import { catalogService } from './services/api'

function App() {
  const [books, setBooks] = useState([])
  const [loading, setLoading] = useState(false)
  const [error, setError] = useState(null)

  const fetchBooks = async (query = '') => {
    setLoading(true)
    setError(null)
    try {
      let data
      if (query) {
        data = await catalogService.search(query)
      } else {
        data = await catalogService.getAll()
      }
      setBooks(data)
    } catch (err) {
      console.error('Failed to fetch books:', err)
      setError('Failed to load books. Please try again.')
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    fetchBooks()
  }, [])

  return (
    <div className="App" style={{ maxWidth: '1000px', margin: '0 auto', padding: '20px' }}>
      <h1>Library Management System</h1>
      <p>Search our catalog to discover your next read.</p>
      
      <SearchBar onSearch={fetchBooks} />
      
      {error && <p style={{ color: 'red' }}>{error}</p>}
      
      <BookList books={books} loading={loading} />
    </div>
  )
}

export default App
