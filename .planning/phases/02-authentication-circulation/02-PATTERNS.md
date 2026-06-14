# Phase 2: Authentication & Circulation - Pattern Map

**Mapped:** 2026-06-14
**Files analyzed:** 8
**Analogs found:** 6 / 8

## File Classification

| New/Modified File | Role | Data Flow | Closest Analog | Match Quality |
|-------------------|------|-----------|----------------|---------------|
| `backend/app/routers/auth.py` | controller | request-response | `backend/app/routers/catalog.py` | exact |
| `backend/app/routers/circulation.py` | controller | request-response | `backend/app/routers/catalog.py` | exact |
| `backend/app/models.py` | model | CRUD | `backend/app/models.py` | exact |
| `backend/app/schemas.py` | model | CRUD | `backend/app/schemas.py` | exact |
| `backend/app/auth_utils.py` | utility | transform | N/A | new |
| `frontend/src/services/authService.js` | service | request-response | `frontend/src/services/api.js` | exact |
| `frontend/src/services/circulationService.js` | service | request-response | `frontend/src/services/api.js` | exact |
| `frontend/src/components/Login.js` | component | request-response | `frontend/src/components/SearchBar.js` | role-match |

## Pattern Assignments

### FastAPI Router Pattern
**Analog:** `backend/app/routers/catalog.py`

**Imports and Router Setup** (lines 1-8):
```python
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession
from ..database import get_db
# ... models and schemas imports

router = APIRouter(prefix="/auth", tags=["auth"])
```

**Async Handler Pattern** (lines 10-25):
```python
@router.post("/login")
async def login(
    form_data: schemas.UserLogin,
    db: AsyncSession = Depends(get_db)
):
    # Business logic with async DB calls
    stmt = select(models.User).where(models.User.username == form_data.username)
    result = await db.execute(stmt)
    user = result.scalar_one_or_none()
    # ...
```

---

### SQLAlchemy 2.0 Model Pattern
**Analog:** `backend/app/models.py`

**Mapped Column Pattern** (lines 10-15):
```python
class User(Base):
    __tablename__ = "users"

    id: Mapped[int] = mapped_column(primary_key=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, index=True, nullable=False)
    hashed_password: Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(String(20), default="student", nullable=False)
```

**Relationship Pattern** (lines 31-35):
```python
    # One-to-many relationship
    borrow_requests: Mapped[List["BorrowRequest"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )
```

---

### Pydantic Schema Pattern
**Analog:** `backend/app/schemas.py`

**Base and Config Pattern** (lines 15-22):
```python
class UserBase(BaseModel):
    username: str
    role: str = "student"

class UserCreate(UserBase):
    password: str

class User(UserBase):
    id: int
    
    model_config = ConfigDict(from_attributes=True)
```

---

### React Service Pattern
**Analog:** `frontend/src/services/api.js`

**Exported Service Object** (lines 7-15):
```javascript
import api from './api';

export const authService = {
  login: async (credentials) => {
    const response = await api.post('/auth/login', credentials);
    return response.data;
  },
  register: async (userData) => {
    const response = await api.post('/auth/register', userData);
    return response.data;
  }
};
```

---

### React Component Pattern
**Analog:** `frontend/src/components/SearchBar.js`

**Form Handling Pattern** (lines 3-15):
```javascript
import React, { useState } from 'react';

const LoginForm = ({ onLogin }) => {
  const [formData, setFormData] = useState({ username: '', password: '' });

  const handleSubmit = (e) => {
    e.preventDefault();
    onLogin(formData);
  };
  
  // Render form with controlled inputs
};
```

## Shared Patterns

### Dependency Injection (Auth Guard)
**Source:** New pattern based on FastAPI security
**Apply to:** Protected routes in `circulation.py` and `catalog.py` (Librarian tasks)
```python
async def get_current_user(
    token: str = Depends(oauth2_scheme),
    db: AsyncSession = Depends(get_db)
):
    # Verify token and return user
    pass

async def get_current_librarian(
    current_user: User = Depends(get_current_user)
):
    if current_user.role != "librarian":
        raise HTTPException(status_code=403, detail="Not enough permissions")
    return current_user
```

### Response Formatting
**Source:** `backend/app/routers/catalog.py`
**Apply to:** All new router endpoints
Consistent use of `response_model` in route decorators to ensure Pydantic validation and filtering.

## No Analog Found

| File | Role | Data Flow | Reason |
|------|------|-----------|--------|
| `backend/app/auth_utils.py` | utility | transform | First implementation of JWT/hashing logic |

## Metadata

**Analog search scope:** `backend/app/`, `frontend/src/`
**Files scanned:** 12
**Pattern extraction date:** 2026-06-14
