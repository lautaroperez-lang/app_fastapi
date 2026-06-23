from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "postgresql://postgres:lautaritoiresm2008@localhost:5432/ecommerce_db"

engine = create_engine(DATABASE_URL)
#  Corregido: autocommit (con doble m) y SessionLocal (sin la m intrusa)
SessionLocal = sessionmaker(autocommit=True, autoflush=False, bind=engine)
Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()