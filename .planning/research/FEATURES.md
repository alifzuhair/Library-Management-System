# Feature Landscape

**Domain:** Library Management System
**Researched:** 2026-06-13

## Table Stakes

Features users expect. Missing = product feels incomplete.

| Feature | Why Expected | Complexity | Notes |
|---------|--------------|------------|-------|
| Catalog Search | Basic utility for finding books. | Med | Use PostgreSQL GIN indexes for speed. |
| User Auth (RBAC) | Distinguish between Student and Librarian. | Med | Use JWT with role claims. |
| Borrowing Requests | Students need to initiate loans. | Low | Simple POST request to create a pending loan. |
| Loan Management | Librarians must approve/reject/return. | Med | State machine: PENDING -> ACTIVE -> RETURNED. |
| Book Management | CRUD for books (Librarians only). | Low | Standard REST endpoints. |

## Differentiators

Features that set product apart. Not expected, but valued.

| Feature | Value Proposition | Complexity | Notes |
|---------|-------------------|------------|-------|
| Availability Alerts | Notifies students when a book returns. | High | Requires notification system (email/socket). |
| Bulk ISBN Import | Speed up cataloging for librarians. | Med | Integration with OpenLibrary API. |
| Digital Book Preview | Allow reading snippets/summaries. | Low | Store 'summary' field in DB. |

## Anti-Features

Features to explicitly NOT build for MVP.

| Anti-Feature | Why Avoid | What to Do Instead |
|--------------|-----------|-------------------|
| Payment Gateway | Fines are complex and high-risk. | Just flag "Overdue" status in dashboard. |
| Real-time Chat | Unnecessary for a 1-week MVP. | Use simple "Notes" field on loan requests. |
| Mobile App | Extra overhead for a web-based goal. | Ensure React UI is responsive (mobile-web). |

## Feature Dependencies

```
Auth (User/Role) → Catalog Search (Permissions)
Book Entry → Book Copy Creation → Borrowing Request
Borrowing Request → Librarian Approval → Active Loan
Active Loan → Return Process → Book Availability Update
```

## MVP Recommendation

Prioritize:
1. **User Auth:** Student/Librarian distinction.
2. **Catalog Search:** Search by Title/Author/ISBN.
3. **Manual Loan Workflow:** Student requests -> Librarian approves -> Librarian returns.
4. **Dashboard:** "My Books" (Student) vs "Pending Approvals" (Librarian).

Defer: Fine calculation, Reservations (Holes), and External API integrations.

## Sources

- [LMS MVP Checklist](https://medium.com/topic/software-engineering)
- [Library Science Circulation Standards](https://www.ala.org/)
