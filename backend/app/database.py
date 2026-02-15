from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base, Session
from app.database.base import Base

from app.config import settings


DATABASE_URL = settings.DATABASE_URL


engine = create_engine(
    DATABASE_URL,
    echo=True,
    future=True
)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine,
)





def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def init_db():

    print("=== LOADING MODELS ===")

    import app.models.user
    print("Loaded user")

    import app.models.chat
    print("Loaded chat")

    import app.models.document
    print("Loaded document")

    import app.models.profile
    print("Loaded profile")

    print("=== REGISTERED TABLES ===")
    print(Base.metadata.tables.keys())

    Base.metadata.create_all(bind=engine)
