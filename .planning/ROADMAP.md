# Roadmap

## Phases
- [ ] **Phase 1: Foundation & Catalog** - Establish the searchable book repository in a Dockerized environment.
- [ ] **Phase 2: Authentication & Circulation** - Implement user identity and the student borrowing request workflow.
- [ ] **Phase 3: Management & Dashboards** - Build librarian tools for loan approval and system-wide tracking.
- [ ] **Phase 4: Polish & Delivery** - Finalize student UX, optimize Docker configurations, and refine UI.

## Phase Details

### Phase 1: Foundation & Catalog
**Goal**: Users can search for books in a Dockerized environment.
**Depends on**: None
**Requirements**: INFRA-01, INFRA-02, CAT-01, CAT-02
**Success Criteria** (what must be TRUE):
  1. `docker-compose up` builds and starts FastAPI, React, and PostgreSQL containers.
  2. Database schema separates "Books" from "Book Copies" (verified by schema inspection).
  3. User can search the catalog via a search bar and receive results from the PostgreSQL GIN index.
**Plans**: 1 plan
- [ ] 01-PLAN.md — Setup Docker, PostgreSQL (Book/Copy separation), and Catalog Search.
**UI hint**: yes

### Phase 2: Authentication & Circulation
**Goal**: Students can securely request to borrow books.
**Depends on**: Phase 1
**Requirements**: AUTH-01, AUTH-02, CIRC-01
**Success Criteria** (what must be TRUE):
  1. Users can register and login as either "Student" or "Librarian".
  2. Students can view book copy availability and click "Request to Borrow".
  3. API prevents non-authenticated or incorrect role users from accessing borrowing logic.
**Plans**: TBD
**UI hint**: yes

### Phase 3: Management & Dashboards
**Goal**: Librarians can manage the library and track all loans.
**Depends on**: Phase 2
**Requirements**: CAT-03, CIRC-02, CIRC-03, DASH-02
**Success Criteria** (what must be TRUE):
  1. Librarian can view a list of all pending borrow requests.
  2. Librarian can approve a request, which updates the copy status to "Borrowed".
  3. Librarian can mark a returned book as "Available", ending the loan record.
**Plans**: TBD
**UI hint**: yes

### Phase 4: Polish & Delivery
**Goal**: Finalize the user experience and ensure deployment readiness.
**Depends on**: Phase 3
**Requirements**: DASH-01
**Success Criteria** (what must be TRUE):
  1. Student can see a list of their current and past loans in their own dashboard.
  2. The application handles empty search results and API errors gracefully with user-facing messages.
  3. All environment variables (DB credentials, API URLs) are managed through Docker-compatible `.env` files.
**Plans**: TBD
**UI hint**: yes

## Progress Table

| Phase | Plans Complete | Status | Completed |
|-------|----------------|--------|-----------|
| 1. Foundation & Catalog | 1/1 | Completed | 2026-06-14 |
| 2. Authentication & Circulation | 0/1 | Not started | - |
| 3. Management & Dashboards | 0/1 | Not started | - |
| 4. Polish & Delivery | 0/1 | Not started | - |
