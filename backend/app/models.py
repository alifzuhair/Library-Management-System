from typing import List, Optional
from sqlalchemy import ForeignKey, String, Text, Computed, Index
from sqlalchemy.orm import Mapped, mapped_column, relationship
from sqlalchemy.dialects.postgresql import TSVECTOR
from .database import Base

class Book(Base):
    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    author: Mapped[str] = mapped_column(String(255), nullable=False)
    isbn: Mapped[Optional[str]] = mapped_column(String(20), unique=True)
    description: Mapped[Optional[str]] = mapped_column(Text)

    # Full-Text Search Vector
    # Combines title and author for searching
    search_vector: Mapped[TSVECTOR] = mapped_column(
        TSVECTOR,
        Computed(
            "to_tsvector('english', title || ' ' || author)",
            persisted=True
        )
    )

    # One-to-many relationship: One Book metadata -> Multiple physical copies
    copies: Mapped[List["BookCopy"]] = relationship(
        back_populates="book",
        cascade="all, delete-orphan"
    )

    __table_args__ = (
        Index("ix_books_search_vector", "search_vector", postgresql_using="gin"),
    )

class BookCopy(Base):
    __tablename__ = "book_copies"

    id: Mapped[int] = mapped_column(primary_key=True)
    book_id: Mapped[int] = mapped_column(ForeignKey("books.id", ondelete="CASCADE"), nullable=False)
    
    # physical identifier (e.g., barcode)
    asset_tag: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    
    # Status: available, borrowed, reserved, lost
    status: Mapped[str] = mapped_column(String(20), default="available", nullable=False)

    book: Mapped["Book"] = relationship(back_populates="copies")
