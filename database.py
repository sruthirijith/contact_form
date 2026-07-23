from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

DATABASE_URL ="postgresql://postgres:1468@localhost:5432/contact_form"

engine =create_engine(DATABASE_URL)

SessionLocal =sessionmaker(
    autocommit =False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()

def get_db():
    db= SessionLocal()
    try:
        yield db
    finally:
        db.close()