from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

database_url = "sqlite:///arabic.db"

engine = create_engine(database_url)
SessionLocal = sessionmaker(bind= engine, expire_on_commit=False)

class Base(DeclarativeBase):
    pass

def create_tables() -> None:
    """Create the tables if they do not exist yet."""
    from arch.database import models

    Base.metadata.create_all(engine)