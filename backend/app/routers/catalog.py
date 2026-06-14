from typing import List
from fastapi import APIRouter, Depends, Query
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
from ..models import Book, BookCopy
from ..schemas import BookSearchResult

router = APIRouter(prefix="/catalog", tags=["catalog"])

@router.get("/search", response_model=List[BookSearchResult])
async def search_books(
    q: str = Query(..., min_length=1),
    db: AsyncSession = Depends(get_db)
):
    """
    Search for books using PostgreSQL Full-Text Search.
    Queries the 'search_vector' which indexes title and author.
    """
    # Use to_tsquery for the search. 
    # plainto_tsquery is safer as it handles spaces and characters better for user input.
    query = func.plainto_tsquery('english', q)
    
    # Select books matching the query
    stmt = (
        select(
            Book.id,
            Book.title,
            Book.author,
            Book.isbn,
            Book.description,
            func.count(BookCopy.id).label("total_copies_count"),
            func.count(BookCopy.id).filter(BookCopy.status == "available").label("available_copies_count")
        )
        .join(BookCopy, Book.id == BookCopy.book_id, isouter=True)
        .where(Book.search_vector.bool_op("@@")(query))
        .group_by(Book.id)
    )
    
    result = await db.execute(stmt)
    return result.all()

@router.get("/books", response_model=List[BookSearchResult])
async def get_all_books(db: AsyncSession = Depends(get_db)):
    """
    Get all books in the catalog.
    """
    stmt = (
        select(
            Book.id,
            Book.title,
            Book.author,
            Book.isbn,
            Book.description,
            func.count(BookCopy.id).label("total_copies_count"),
            func.count(BookCopy.id).filter(BookCopy.status == "available").label("available_copies_count")
        )
        .join(BookCopy, Book.id == BookCopy.book_id, isouter=True)
        .group_by(Book.id)
    )
    
    result = await db.execute(stmt)
    return result.all()
