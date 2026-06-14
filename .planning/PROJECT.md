# Project: Library Management System

## Core Value
Digitize library operations to provide a seamless search and borrowing experience for students while giving librarians robust management and tracking tools.

## Success Criteria (MVP)
1. **Dockerized Environment:** One command (`docker-compose up`) starts the full stack (FastAPI, React, PostgreSQL).
2. **Catalog Search:** Performant book searching using PostgreSQL GIN indexes (Title/Author/ISBN).
3. **Inventory Management:** Correct data modeling distinguishing between "Books" (metadata) and "Book Copies" (physical items).
4. **Loan Workflow:** Manual approval/rejection of borrowing requests by librarians.
5. **Dashboard Tracking:** Role-based dashboards for Students (my loans) and Librarians (all loans/requests).

## Tech Stack
- **Backend:** Python (FastAPI)
- **Frontend:** React
- **Database:** PostgreSQL
- **Infrastructure:** Docker, Docker Compose

## Constraints
- **Timeline:** 1 week for MVP.
- **Scope:** Focus on core circulation; defer fine calculations and external ISBN API integrations.
