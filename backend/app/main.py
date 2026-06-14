from fastapi import FastAPI
from .routers import catalog
from .database import engine, Base

app = FastAPI(title="Library Management System")

@app.on_event("startup")
async def startup():
    # Create tables on startup
    # In a real production app, we would use Alembic migrations
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

app.include_router(catalog.router)

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.get("/")
def read_root():
    return {"message": "Welcome to the Library Management System API"}
