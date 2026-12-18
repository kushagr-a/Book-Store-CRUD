from sqlmodel import SQLModel, Field
from datetime import datetime, timezone
from typing import Optional

# Database Table
class Book(SQLModel, table=True):

    id: int | None = Field(default=None, primary_key=True)

    title: str
    author: str
    published_month_name: str
    published_year: int

    description: str | None = None

    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))


# Input Schema
class BookCreate(SQLModel):

    title: str
    author: str
    published_month_name: str
    published_year: int

    description: str | None = None


# Response Schema
class BookRead(SQLModel):

    id: int
    title: str
    author: str
    published_month_name: str
    published_year: int

    description: str | None = None
    created_at: datetime


# Update Schema
class BookUpdate(SQLModel):

    title: Optional[str] = None
    description: Optional[str] = None
