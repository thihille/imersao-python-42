from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, Session
import os
from dotenv import load_dotenv
from typing import Generator

# database.py: Configuração do banco de dados e implementação das operações CRUD

load_dotenv()

DB_USER: str | None = os.getenv("POSTGRES_USER")
DB_PASS: str | None = os.getenv("POSTGRES_PASSWORD")
DB_NAME: str | None = os.getenv("POSTGRES_DB")
DB_HOST: str = os.getenv("POSTGRES_HOST", "localhost")

if not all([DB_USER, DB_PASS, DB_NAME]):
    raise ValueError("Variáveis de ambiente POSTGRES_USER, POSTGRES_PASSWORD e POSTGRES_DB são obrigatórias")

DATABASE_URL: str = f"postgresql+psycopg2://{DB_USER}:{DB_PASS}@{DB_HOST}/{DB_NAME}"

engine = create_engine(DATABASE_URL)
SessionLocal: sessionmaker[Session] = sessionmaker(autocommit=False, autoflush=False, bind=engine)


def get_db() -> Generator[Session, None, None]:
    """
    Fornece uma sessão do SQLAlchemy.
    É usada com Depends() no FastAPI.
    """
    db: Session = SessionLocal()
    try:
        yield db
    finally:
        db.close()
