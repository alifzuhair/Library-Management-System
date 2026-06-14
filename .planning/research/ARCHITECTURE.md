# Architecture Patterns

**Domain:** Library Management System
**Researched:** 2026-06-13

## Recommended Architecture

A three-tier service architecture orchestrated by Docker Compose.

- **Frontend:** React SPA (Vite/CRA)
- **Backend:** FastAPI (Python)
- **Database:** PostgreSQL (with Full-Text Search)

### Component Boundaries

| Component | Responsibility | Communicates With |
|-----------|---------------|-------------------|
| React UI | Dashboard, Search Results, Request Forms. | Backend API (REST) |
| FastAPI | Auth logic, Search query building, Loan state transitions. | PostgreSQL, React UI |
| PostgreSQL | Persisting metadata, Tracking copy inventory, GIN indexing. | FastAPI |

### Data Flow

1. **Search:** React -> FastAPI -> SQL (to_tsvector) -> PostgreSQL (GIN Index) -> React.
2. **Borrowing:** Student React -> FastAPI (Role Check) -> DB (Create Pending Loan) -> Librarian React (Refresh) -> FastAPI (Approve) -> DB (Update Status).

## Patterns to Follow

### Pattern 1: Book vs. Copy Separation
**What:** Distinguishing the "Title" from the physical unit.
**When:** Essential for any library system.
**Example:**
```sql
CREATE TABLE books (book_id SERIAL PRIMARY KEY, title TEXT, isbn TEXT);
CREATE TABLE book_copies (copy_id SERIAL PRIMARY KEY, book_id INT REFERENCES books, status TEXT);
```

### Pattern 2: FastAPI Role Dependency
**What:** Centralized RBAC enforcement using dependencies.
**When:** Securing Librarian routes vs Student routes.
**Example:**
```python
def get_current_librarian(user: User = Depends(get_current_user)):
    if user.role != "librarian":
        raise HTTPException(status_code=403)
    return user
```

## Anti-Patterns to Avoid

### Anti-Pattern 1: Hard-coded Status Strings
**What:** Using "Borrowed" as a raw string everywhere.
**Why bad:** Leads to typos and fragile state logic.
**Instead:** Use Enums (Python `enum` and Postgres `TYPE ENUM`).

### Anti-Pattern 2: N+1 Search Queries
**What:** Fetching each book's author in a separate query during search results.
**Why bad:** Extremely slow as catalog grows.
**Instead:** Use SQL `JOIN` or SQLAlchemy `selectinload`.

## Scalability Considerations

| Concern | At 100 users | At 10K users | At 1M users |
|---------|--------------|--------------|-------------|
| Catalog Search | Postgres GIN Index | GIN + Read Replicas | Elasticsearch / Algolia |
| Book Copies | Simple Table | Partial Indexes | Partitioning by Branch |
| Auth | JWT (Stateless) | JWT + Redis Blacklist | Dedicated Auth Service |

## Sources

- [Postgres Full-Text Search Best Practices](https://www.postgresql.org/docs/current/textsearch.html)
- [FastAPI Dependency Injection Guide](https://fastapi.tiangolo.com/tutorial/dependencies/)
