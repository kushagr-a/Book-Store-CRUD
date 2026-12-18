from sqlmodel import SQLModel, Session, create_engine
import os
from dotenv import load_dotenv

# 1. load the database URL from the .env file
load_dotenv()
DATABASE_URL = os.getenv("DATABASE_URL")


# 2. Database engine create karo
engine = create_engine(
    DATABASE_URL, 
    echo=True
)


# 3. Database tables create karo
def create_db_and_tables():
    SQLModel.metadata.create_all(engine)


# 4. Database session provide karo
def get_session():
    with Session(engine) as session:
        yield session