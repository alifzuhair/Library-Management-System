# Technology Stack

**Project:** Library Management System
**Researched:** 2026-06-13

## Recommended Stack

### Core Framework
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| FastAPI | ^0.100.0 | Backend API | High performance, automatic Swagger docs, excellent dependency injection for RBAC. |
| React | ^18.2.0 | Frontend UI | Component-based architecture; ideal for separate Student/Librarian views. |
| Python | ^3.11 | Language | Standard for FastAPI; excellent library support for data handling. |

### Database
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| PostgreSQL | ^15.0 | Primary Store | Supports complex relations, GIN indexes for full-text search, and ACID compliance for loans. |

### Infrastructure
| Technology | Version | Purpose | Why |
|------------|---------|---------|-----|
| Docker | ^24.0 | Containerization | Ensures "works on my machine" consistency; simplifies PostgreSQL and Redis setup. |
| Docker Compose| ^2.20 | Orchestration | Simplifies running multi-container setup (API, Frontend, DB). |

### Supporting Libraries
| Library | Version | Purpose | When to Use |
|---------|---------|---------|-------------|
| SQLAlchemy | ^2.0 | ORM | All database interactions; supports Postgres FTS features. |
| Pydantic | ^2.0 | Data Validation | Backend request/response validation; integral to FastAPI. |
| PyJWT | ^2.7 | Security | Implementation of JWT-based RBAC. |
| React Router | ^6.14 | Navigation | Managing Student vs. Librarian dashboard routes. |
| Axios | ^1.4 | API Client | Frontend data fetching. |

## Alternatives Considered

| Category | Recommended | Alternative | Why Not |
|----------|-------------|-------------|---------|
| Backend | FastAPI | Django | FastAPI is lighter and faster for modern React-based SPAs; faster to prototype 1-week MVP. |
| Search | Postgres FTS | Elasticsearch | Elasticsearch is overkill for a 1-week MVP; Postgres GIN indexes are sufficient and simpler to manage. |
| State | React Context | Redux | React Context is sufficient for MVP-level auth/state; Redux adds unnecessary boilerplate for 1 week. |

## Installation

```bash
# Core Backend
pip install fastapi uvicorn sqlalchemy psycopg2-binary pydantic pyjwt

# Frontend
npx create-react-app frontend
npm install axios react-router-dom

# Infrastructure
# Create docker-compose.yml as researched in ARCHITECTURE.md
docker-compose up --build
```

## Sources

- [Postgres Pro: GIN Indexes](https://www.postgrespro.com/docs/postgresql/15/gin)
- [FastAPI Documentation: Security & Roles](https://fastapi.tiangolo.com/tutorial/security/)
- [Docker Hub: PostgreSQL Image](https://hub.docker.com/_/postgres)
