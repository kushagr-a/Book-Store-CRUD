from fastapi import APIRouter, Depends, HTTPException, Query
from sqlmodel import Session
from database import get_session
from models import Book, BookCreate, BookUpdate, BookRead

# tags are used to group endpoints in the documentation
router = APIRouter(prefix="/api/books", tags=["books"])

# From here we are creating roting endpoints for CRUD applications


# Create a new book
@router.post("/createBook", response_model=BookRead)
def create_book(book: BookCreate, session: Session = Depends(get_session)):
    """Create a new book in the database."""
    try:
        new_book = Book(**book.model_dump())
        session.add(new_book)
        session.commit()
        session.refresh(new_book)
        return new_book
    except Exception:
        session.rollback()  # this is used to rollback when an error occurs during the database operation, ensuring that the database remains in a consistent state.

        raise HTTPException(
            status_code=500, 
            detail="An error occurred while creating the book."
        )


# Get all books with pagination
@router.get("/getAllBooks", response_model=list[BookRead])
def get_all_books(
    skip: int = Query(0, ge=0, description="Number of records to skip for pagination."),
    limit: int = Query(
        10,
        ge=1,
        le=100,
        description="Maximum number of records to return for pagination.",
    ),
    session: Session = Depends(get_session),
):
    """Retrieve all books from the database."""

    try:
        if limit > 25:
            raise HTTPException(
                status_code=400, 
                detail="Limit cannot exceed 25."
                )

        # if list is empty then return 404 error
        if session.query(Book).count() == 0:

            raise HTTPException(
                status_code=404, 
                detail="No books found in the database."
            )

        books = session.query(Book).offset(skip).limit(limit).all()
        return books
    except Exception:
        raise HTTPException(
            status_code=500, 
            detail="An error occurred while retrieving the books."
        )

# get a book by id using query parameter
@router.get("/getBookById", response_model=BookRead)
def get_book_by_id(book_id: int = Query(..., description="The ID of the book to retrive."), session: Session = Depends(get_session)):
    """Retrieve a book by its ID from the database."""
    try:
        book = session.get(Book, book_id)
        if not book:
            raise HTTPException(
                status_code=404, 
                detail=f"Book with ID {book_id} not found."
            )
        return book
    except Exception:
        raise HTTPException(
            status_code=500, 
            detail="An error occurred while retrieving the book."
        )

# Update a book by id using query parameter
@router.patch("/updateBookById", response_model = BookRead)
def update_book_by_id(
    book_id: int = Query(..., description="The ID of the book to update."),
    book_update: BookUpdate = ...,
    session: Session = Depends(get_session)
):
    """Update a book by its ID in the database."""
    try:
        book = session.get(Book, book_id)
        if not book:
            raise HTTPException(
                status_code=404,
                detail=f"Book with ID {book_id} not found."
            )

        # Update the book fields if they are provided in the request
        book_data = book_update.model_dump(exclude_unset=True)
        for key, value in book_data.items():
            setattr(book, key, value)

        session.add(book)
        session.commit()
        session.refresh(book)
        return book
    except Exception:
        session.rollback()
        raise HTTPException(
            status_code = 500,
            detail = "An error occurred while updating the book."
        )


# Delete a book by id using query parameter
@router.delete("/deleteBookById")
def delete_book_by_id(book_id: int = Query(..., description = "The ID of the book to delete."), session: Session = Depends(get_session)):
    """Delete a book by its ID from the database."""
    try:
        book = session.get(Book, book_id)
        if not book:
            raise HTTPException(
                status_code = 404,
                detail = f"Book with ID {book_id} not found."
            )
        session.delete(book)
        session.commit()
        return(f"Book with ID {book_id} deleted successfully.")
    except Exception:
        session.rollback()
        raise HTTPException(
            status_code = 500,
            detail = "An error occurred while deleting the book."
        )