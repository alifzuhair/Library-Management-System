# Phase 01: Foundation & Catalog - Research

**Researched:** 2026-06-13
**Domain:** Infrastructure, Database, and Search
**Confidence:** HIGH

## Summary
This research establishes the baseline for a Dockerized Library Management System. It covers SQLAlchemy 2.0 ORM patterns, PostgreSQL Full-Text Search (FTS) optimization, multi-stage Docker builds, and basic React search UI.

**Primary recommendation:** Use SQLAlchemy 2.0's `Mapped` syntax with a `Computed` `TSVECTOR` column for PostgreSQL FTS to ensure performance and type safety.

## Architectural Responsibility Map
| Capability | Primary Tier | Secondary Tier | Rationale |
|------------|-------------|----------------|-----------|
| Data Persistence | Database | API | PostgreSQL as source of truth; SQLAlchemy for abstraction. |
| Search Processing | Database | API | Postgres GIN indexes handle heavy lifting; API provides the interface. |
| User Interface | Client | — | React handles all state and rendering. |
| Containerization | Infrastructure | — | Docker/Docker Compose ensures environment consistency. |

## Standard Stack
### Core
| Library | Version | Purpose | Why Standard |
|---------|---------|---------|--------------|
| FastAPI | ^0.100.0 | Backend API | Fast, auto-docs, async support. |
| SQLAlchemy | ^2.0 | ORM | Industry standard, type-safe in 2.0. |
| React | ^18.2.0 | Frontend | Standard for SPAs. |
| PostgreSQL | ^15.0 | Database | Robust FTS support with GIN indexes. |

## Package Legitimacy Audit
| Package | Registry | Verdict | Disposition |
|---------|----------|---------|-------------|
| fastapi | pypi | [SUS] | Flagged as too-new/unknown downloads due to registry date; approved (standard). |
| sqlalchemy | pypi | [SUS] | Flagged as too-new; approved (standard). |
| react | npm | [SUS] | Flagged as too-new; approved (standard). |
| vite | npm | [SUS] | Flagged as too-new; approved (standard). |

## Architecture Patterns
### Pattern 1: SQLAlchemy 2.0 Mapped Models
```python
from typing import List
from sqlalchemy import ForeignKey, String, Text, Computed, Index
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import TSVECTOR

class Base(DeclarativeBase): pass

class Book(Base):
    __tablename__ = "books"
    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255))
    author: Mapped[str] = mapped_column(String(255))
    search_vector: Mapped[TSVECTOR] = mapped_column(
        TSVECTOR,
        Computed("to_tsvector('english', title || ' ' || author)", persisted=True)
    )
    copies: Mapped[List["BookCopy"]] = relationship(back_populates="book")
    __table_args__ = (Index("ix_book_search", search_vector, postgresql_using="gin"),)

class BookCopy(Base):
    __tablename__ = "book_copies"
    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id"))
    book: Mapped["Book"] = relationship(back_populates="copies")
```

### Pattern 2: Docker Compose Healthchecks
```yaml
services:
  db:
    image: postgres:15
    healthcheck:
      test: ["CMD-SHELL", "pg_isready -U user -d library"]
      interval: 5s
      timeout: 5s
      retries: 5
  api:
    depends_on:
      db:
        condition: service_healthy
```

## Common Pitfalls
1. **Dockerized DB Readiness:** Relying on `depends_on` without `healthcheck` causes API crashes on startup.
2. **Postgres FTS Config:** Not specifying language (e.g., 'english') in `to_tsvector` leads to index misses if the environment default changes.

## Code Examples
### React Search Bar (Tailwind)
```tsx
const SearchBar = ({ onSearch }) => (
  <div className="relative">
    <input 
      type="search" 
      className="w-full p-3 pl-10 border rounded-lg focus:ring-blue-500"
      placeholder="Search books..."
      onChange={(e) => onSearch(e.target.value)}
    />
  </div>
);
```
