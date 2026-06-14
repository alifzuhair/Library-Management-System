from typing import List, Optional
from pydantic import BaseModel, ConfigDict

class BookCopyBase(BaseModel):
    asset_tag: str
    status: str = "available"

class BookCopyCreate(BookCopyBase):
    pass

class BookCopy(BookCopyBase):
    id: int
    book_id: int
    
    model_config = ConfigDict(from_attributes=True)

class BookBase(BaseModel):
    title: str
    author: str
    isbn: Optional[str] = None
    description: Optional[str] = None

class BookCreate(BookBase):
    pass

class Book(BookBase):
    id: int
    copies: List[BookCopy] = []

    model_config = ConfigDict(from_attributes=True)

class BookSearchResult(BookBase):
    id: int
    available_copies_count: int
    total_copies_count: int

    model_config = ConfigDict(from_attributes=True)
