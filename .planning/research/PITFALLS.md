# Domain Pitfalls

**Domain:** Library Management System
**Researched:** 2026-06-13

## Critical Pitfalls

Mistakes that cause rewrites or major issues.

### Pitfall 1: Mixing Metadata with Physical Inventory
**What goes wrong:** Adding an `is_borrowed` flag directly to the `Books` table.
**Why it happens:** Simplified thinking ("I have a book, it's either here or not").
**Consequences:** Cannot track multiple copies of the same book (e.g., 5 copies of "The Great Gatsby").
**Prevention:** Always use a junction or child table (`BookCopies`) for physical items.
**Detection:** Can you search for "The Great Gatsby" and see "3 of 5 available"? If not, the model is likely flawed.

### Pitfall 2: Naive SQL LIKE Search
**What goes wrong:** Using `SELECT * FROM books WHERE title LIKE '%query%'`.
**Why it happens:** Easy to implement initially.
**Consequences:** Performance tanks as the catalog reaches thousands of books. No support for ranking or stem-searching (e.g., "borrow" vs "borrowing").
**Prevention:** Use PostgreSQL Full-Text Search with a GIN index from Day 1.

## Moderate Pitfalls

### Pitfall 1: Statelessness vs. Fine Calculation
**What goes wrong:** Calculating fines only when a user visits their dashboard.
**Prevention:** Store a `fine_amount` in the DB and use a background task (or simple logic on return) to update it, rather than calculating on every page load.

### Pitfall 2: CORS and Docker Networking
**What goes wrong:** Frontend cannot reach Backend because of `localhost` vs `backend-service` name confusion in Docker.
**Prevention:** Use a shared Docker network and set the `BACKEND_URL` in React via environment variables.

## Minor Pitfalls

### Pitfall 1: ISBN Format Inconsistency
**What goes wrong:** Mixing ISBN-10 and ISBN-13 formats without normalization.
**Prevention:** Normalize all ISBNs to ISBN-13 (strip hyphens/spaces) before storage.

## Phase-Specific Warnings

| Phase Topic | Likely Pitfall | Mitigation |
|-------------|---------------|------------|
| Phase 1: Docker | Database persistence | Ensure volume mapping for `/var/lib/postgresql/data`. |
| Phase 2: Circulation | Concurrent loans | Use DB transactions and check availability within the transaction. |
| Phase 3: Dashboard | Permission Leakage | Use backend RBAC guards; do not rely on frontend "hiding" of buttons. |

## Sources

- [Post-mortem: Building a Library App](https://dev.to/search?q=library+system)
- [Database Normalization Rules](https://en.wikipedia.org/wiki/Database_normalization)
