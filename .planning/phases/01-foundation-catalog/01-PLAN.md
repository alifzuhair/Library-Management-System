---
phase: 01-foundation-catalog
plan: 01
type: execute
wave: 1
depends_on: []
files_modified: [docker-compose.yml, backend/Dockerfile, frontend/Dockerfile, .env, backend/requirements.txt, backend/app/main.py, backend/app/models.py, backend/app/database.py, backend/app/schemas.py, backend/app/routers/catalog.py, frontend/src/services/api.js, frontend/src/components/SearchBar.js, frontend/src/components/BookList.js, frontend/src/App.js]
autonomous: false
requirements: [INFRA-01, INFRA-02, CAT-01, CAT-02]
must_haves:
  truths:
    - "Docker Compose successfully builds and starts backend (FastAPI), frontend (React), and db (PostgreSQL) containers."
    - "Database schema implements the Book/BookCopy separation and a GIN index for search."
    - "Searching for a known book title or author in the UI returns the correct results from the database."
  artifacts:
    - path: "docker-compose.yml"
      provides: "Multi-service orchestration with healthchecks"
    - path: "backend/app/models.py"
      provides: "SQLAlchemy 2.0 models for Books and BookCopies"
    - path: "backend/app/routers/catalog.py"
      provides: "FastAPI search endpoint using PostgreSQL FTS"
  key_links:
    - from: "frontend/src/services/api.js"
      to: "backend/app/routers/catalog.py"
      via: "Axios GET /catalog/search"
      pattern: "get.*catalog/search"
    - from: "backend/app/models.py"
      to: "PostgreSQL"
      via: "SQLAlchemy Mapped syntax and TSVECTOR"
      pattern: "TSVECTOR"
---

<objective>
Establish the foundation of the Library Management System by setting up a Dockerized environment with a searchable book catalog. This includes the infrastructure (Docker), the data model (PostgreSQL with Book/Copy separation), and the search functionality (PostgreSQL FTS + React UI).

Purpose: Provide a stable, reproducible development environment and the core value of book discovery.
Output: A fully functional multi-container application where users can search a book catalog.
</objective>

<execution_context>
@$HOME/.gemini/gsd-core/workflows/execute-plan.md
@$HOME/.gemini/gsd-core/templates/summary.md
</execution_context>

<context>
@.planning/PROJECT.md
@.planning/ROADMAP.md
@.planning/phases/01-foundation-catalog/01-RESEARCH.md
@.planning/phases/01-foundation-catalog/01-PATTERNS.md
</context>

<tasks>

<task type="checkpoint:human-verify" gate="blocking-human">
  <name>Task 1: Package Legitimacy Gate</name>
  <what-built>Initial project dependency list</what-built>
  <how-to-verify>
    Verify the following [SUS] packages from 01-RESEARCH.md:
    - fastapi (pypi)
    - sqlalchemy (pypi)
    - react (npm)
    - vite (npm)
    
    Check for typosquatting and maintainer legitimacy on pypi.org and npmjs.com.
  </how-to-verify>
  <resume-signal>approved</resume-signal>
</task>

<task type="auto">
  <name>Task 2: Core Infrastructure & Service Orchestration</name>
  <files>docker-compose.yml, backend/Dockerfile, frontend/Dockerfile, .env, backend/requirements.txt, backend/app/main.py</files>
  <action>
    - Create `backend/requirements.txt` with `fastapi`, `uvicorn`, `sqlalchemy`, `psycopg2-binary`, `pydantic-settings`.
    - Create a multi-stage `backend/Dockerfile` using `python:3.11-slim`.
    - Create a `frontend/Dockerfile` for a React development environment (using node:18-slim).
    - Create `docker-compose.yml` with three services: `db` (postgres:15), `backend`, and `frontend`.
    - Implement healthchecks for `db` (using `pg_isready`) and ensure `backend` waits for `db` to be healthy.
    - Initialize `backend/app/main.py` with a basic FastAPI app and healthcheck endpoint.
    - Create a root `.env` file with default PostgreSQL credentials.
  </action>
  <verify>
    <automated>docker-compose up -d --build && docker-compose ps</automated>
  </verify>
  <done>All services are running and reporting healthy in Docker Compose.</done>
</task>

<task type="auto">
  <name>Task 3: Data Modeling & Database Foundation</name>
  <files>backend/app/models.py, backend/app/database.py, backend/app/schemas.py</files>
  <action>
    - Setup SQLAlchemy 2.0 engine and session in `backend/app/database.py`.
    - Implement `Book` and `BookCopy` models in `backend/app/models.py` using `Mapped` and `mapped_column` (per Pattern 1).
    - **Book/Copy Separation**: `Book` stores metadata (title, author, isbn); `BookCopy` stores physical instance status (available/borrowed).
    - **PostgreSQL FTS**: Add a `search_vector` column to the `Book` model using `TSVECTOR` and `Computed` for title and author. Add a GIN index on this column.
    - Create `backend/app/schemas.py` for Pydantic models.
    - Implement a startup event or script to run `Base.metadata.create_all()` for table initialization.
  </action>
  <verify>
    <automated>docker-compose exec backend python -c "from app.database import engine; from app.models import Base; Base.metadata.create_all(bind=engine)"</automated>
  </verify>
  <done>Database tables created with correct relationships and GIN index.</done>
</task>

<task type="auto">
  <name>Task 4: Catalog Search Implementation (API & UI)</name>
  <files>backend/app/routers/catalog.py, frontend/src/services/api.js, frontend/src/components/SearchBar.js, frontend/src/components/BookList.js, frontend/src/App.js</files>
  <action>
    - Create `backend/app/routers/catalog.py` with a `GET /catalog/search?q=...` endpoint.
    - Use SQLAlchemy `.match()` or `to_tsquery` to perform full-text search against the `search_vector`.
    - Create `frontend/src/services/api.js` using Axios to call the backend.
    - Implement `SearchBar.js` (input component) and `BookList.js` (results display) in React.
    - Integrate components in `App.js` to create a functional search page.
    - Ensure the UI handles empty states and basic loading indicators.
  </action>
  <verify>
    <automated>curl -s "http://localhost:8000/catalog/search?q=test" | grep -q "\["</automated>
  </verify>
  <done>User can perform searches in the UI and receive results from the backend catalog.</done>
</task>

</tasks>

<threat_model>
## Trust Boundaries
| Boundary | Description |
|----------|-------------|
| Internet -> API | Untrusted search queries enter the system |
| API -> Database | Internal connection for data retrieval |

## STRIDE Threat Register
| Threat ID | Category | Component | Disposition | Mitigation Plan |
|-----------|----------|-----------|-------------|-----------------|
| T-01-SC | Tampering | npm/pip installs | mitigate | slopcheck + blocking human checkpoint for [SUS] packages |
| T-01-02 | Information Disclosure | Database | mitigate | Do not expose raw database errors to the frontend; use generic 500s |
| T-01-03 | Elevation of Privilege | API | mitigate | Catalog search is read-only; no write operations allowed without auth (Phase 2) |
</threat_model>

<verification>
1. Run `docker-compose up --build`.
2. Access `http://localhost:8000/docs` and test the search endpoint with manual seeds if necessary.
3. Access `http://localhost:3000` and use the search bar to find books.
</verification>

<success_criteria>
The catalog is searchable, data is persisted in Postgres with a clear Book/Copy distinction, and the entire stack runs via Docker Compose.
</success_criteria>

<output>
Create `.planning/phases/01-foundation-catalog/01-01-SUMMARY.md` when done
</output>
