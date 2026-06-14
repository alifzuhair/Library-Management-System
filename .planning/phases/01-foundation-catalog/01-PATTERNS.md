# Phase 1: Foundation & Catalog - Pattern Map

**Mapped:** 2026-06-13
**Files analyzed:** 0 (Empty codebase)
**Analogs found:** N/A (Providing standard patterns for the chosen stack)

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `backend/app/main.py` | controller | request-response | N/A (Standard) | new |
| `backend/app/models.py` | model | transform | N/A (Standard) | new |
| `backend/app/schemas.py` | model | transform | N/A (Standard) | new |
| `backend/app/database.py` | provider | transform | N/A (Standard) | new |
| `backend/app/routers/catalog.py` | controller | CRUD / Search | N/A (Standard) | new |
| `frontend/src/App.js` | component | request-response | N/A (Standard) | new |
| `frontend/src/services/api.js` | service | request-response | N/A (Standard) | new |
| `docker-compose.yml` | config | batch | N/A (Standard) | new |

## Pattern Assignments

### Backend: FastAPI & SQLAlchemy (Role: Controller/Model)

**Directory Structure Pattern:**
```text
backend/
├── app/
│   ├── main.py
│   ├── database.py
│   ├── models.py
│   ├── schemas.py
│   └── routers/
│       └── catalog.py
├── .env
├── Dockerfile
└── requirements.txt
```

**FastAPI Router Pattern (`backend/app/routers/catalog.py`):**
```python
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from .. import models, schemas, database

router = APIRouter(prefix="/catalog", tags=["catalog"])

@router.get("/search", response_model=list[schemas.Book])
def search_books(q: str, db: Session = Depends(database.get_db)):
    # Using Postgres Full-Text Search via SQLAlchemy
    results = db.query(models.Book).filter(
        models.Book.__ts_vector__.match(q)
    ).all()
    return results
```

**SQLAlchemy 2.0 Model Pattern (`backend/app/models.py`):**
```python
from sqlalchemy import Column, Integer, String, ForeignKey, Text
from sqlalchemy.orm import relationship, DeclarativeBase
from sqlalchemy.dialects.postgresql import TSVECTOR

class Base(DeclarativeBase):
    pass

class Book(Base):
    __tablename__ = "books"
    id = Column(Integer, primary_key=True)
    title = Column(String, nullable=False)
    isbn = Column(String, unique=True)
    description = Column(Text)
    # GIN index for search will be added via migration/SQL
    
    copies = relationship("BookCopy", back_populates="book")

class BookCopy(Base):
    __tablename__ = "book_copies"
    id = Column(Integer, primary_key=True)
    book_id = Column(Integer, ForeignKey("books.id"))
    status = Column(String, default="available") # Use Enum in practice
    
    book = relationship("Book", back_populates="copies")
```

---

### Frontend: React & Axios (Role: Component/Service)

**Directory Structure Pattern:**
```text
frontend/
├── src/
│   ├── components/
│   │   ├── SearchBar.js
│   │   └── BookList.js
│   ├── services/
│   │   └── api.js
│   ├── App.js
│   └── index.js
├── .env
└── Dockerfile
```

**Axios Service Pattern (`frontend/src/services/api.js`):**
```javascript
import axios from 'axios';

const api = axios.create({
  baseURL: process.env.REACT_APP_API_URL || 'http://localhost:8000',
});

export const searchBooks = (query) => api.get(`/catalog/search?q=${query}`);
```

**Component Pattern (`frontend/src/components/BookList.js`):**
```javascript
import React, { useState, useEffect } from 'react';
import { searchBooks } from '../services/api';

const BookList = ({ query }) => {
  const [books, setBooks] = useState([]);
  const [loading, setLoading] = useState(false);

  useEffect(() => {
    if (!query) return;
    setLoading(true);
    searchBooks(query)
      .then(res => setBooks(res.data))
      .catch(err => console.error(err))
      .finally(() => setLoading(false));
  }, [query]);

  if (loading) return <div>Loading...</div>;
  return (
    <ul>
      {books.map(book => <li key={book.id}>{book.title}</li>)}
    </ul>
  );
};
```

---

### Infrastructure: Docker Compose (Role: Config)

**Service Linkage Pattern (`docker-compose.yml`):**
```yaml
services:
  db:
    image: postgres:15
    environment:
      POSTGRES_DB: library
      POSTGRES_USER: user
      POSTGRES_PASSWORD: password
    volumes:
      - postgres_data:/var/lib/postgresql/data

  backend:
    build: ./backend
    env_file: ./backend/.env
    depends_on:
      - db
    ports:
      - "8000:8000"

  frontend:
    build: ./frontend
    ports:
      - "3000:3000"
    environment:
      - REACT_APP_API_URL=http://localhost:8000
```

## Shared Patterns

### Error Handling (Backend)
**Pattern:** Global exception handlers for standard HTTP responses.
```python
@app.exception_handler(HTTPException)
async def http_exception_handler(request, exc):
    return JSONResponse(
        status_code=exc.status_code,
        content={"message": exc.detail},
    )
```

### Database Migration Pattern
**Pattern:** For Phase 1 MVP, use SQLAlchemy's built-in creation. For subsequent phases, introduce Alembic.
```python
# backend/app/database.py
def init_db():
    from .models import Base
    Base.metadata.create_all(bind=engine)
```

### Environment Configuration
**Pattern:** Use `.env` files for both Backend and Frontend, injected via Docker.
- Backend: `DATABASE_URL=postgresql://user:password@db:5432/library`
- Frontend: `REACT_APP_API_URL=http://localhost:8000`

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| All files | N/A | N/A | Initial codebase setup |

## Metadata

**Analog search scope:** Project root (currently empty)
**Files scanned:** 0
**Pattern extraction date:** 2026-06-13
