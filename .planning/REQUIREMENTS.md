# Requirements

## v1: MVP Core

### Infrastructure (INFRA)
- **INFRA-01:** Setup multi-container Docker environment (FastAPI, React, PostgreSQL).
- **INFRA-02:** Database schema with Book/Copy separation to track physical inventory.

### Catalog (CAT)
- **CAT-01:** Book searching by title, author, or ISBN.
- **CAT-02:** Use PostgreSQL GIN indexes for performant full-text search.
- **CAT-03:** CRUD operations for Books (Librarian only).

### Authentication (AUTH)
- **AUTH-01:** Role-based Authentication (Student and Librarian roles).
- **AUTH-02:** Secure API endpoints based on user role.

### Circulation (CIRC)
- **CIRC-01:** Student can submit a borrowing request for a specific book copy.
- **CIRC-02:** Librarian can approve or reject pending requests.
- **CIRC-03:** Librarian can mark a book as returned, making the copy available again.

### Dashboard (DASH)
- **DASH-01:** Student dashboard showing current loans and status.
- **DASH-02:** Librarian dashboard showing all active loans and pending requests.

## v2: Future Enhancements
- Automated fine calculation.
- ISBN auto-fill via external API.
- Email notifications for due dates.

## Traceability

| ID | Phase | Status |
|----|-------|--------|
| INFRA-01 | Phase 1 | Pending |
| INFRA-02 | Phase 1 | Pending |
| CAT-01 | Phase 1 | Pending |
| CAT-02 | Phase 1 | Pending |
| CAT-03 | Phase 3 | Pending |
| AUTH-01 | Phase 2 | Pending |
| AUTH-02 | Phase 2 | Pending |
| CIRC-01 | Phase 2 | Pending |
| CIRC-02 | Phase 3 | Pending |
| CIRC-03 | Phase 3 | Pending |
| DASH-01 | Phase 4 | Pending |
| DASH-02 | Phase 3 | Pending |
