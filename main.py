from fastapi import FastAPI
from contextlib import asynccontextmanager

from database import create_db_and_tables
from router.routes import router as books_router

# Lifespan context manager for FastAPI application
@asynccontextmanager # this is used for managing the lifespan of the FastAPI application, allowing you to run startup and shutdown code.
async def lifespan(app: FastAPI):
    # Startup code here (if needed)
    create_db_and_tables() # this is the function from database.py that creates the tables in the database
    print("Database tables created successfully.")
    yield # this is where the application runs, and after this point, the shutdown code will be executed
    # Shutdown code here (if needed)
    print("Application shutdown complete. : Cleaning up resources.")

app = FastAPI(
    lifespan=lifespan,

    title="Book Store CRUD API",
    description="This is a simple CRUD API for managing books in a bookstore.",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

app.include_router(books_router)

@app.get("/healthz")
def health_check():
    return {
        "project": "Book Store CRUD API",
        "status": "ok",
        "message": "The API is healthy and running."
    }