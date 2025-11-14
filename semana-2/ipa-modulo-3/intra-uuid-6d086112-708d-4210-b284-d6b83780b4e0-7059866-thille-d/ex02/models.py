from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import declarative_base 
from database import engine

# models.py: Definições das classes (tabelas) do banco de dados.

print("Criando as tabelas com o comando 'python3 models.py'")
Base = declarative_base()

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)

Base.metadata.create_all(bind=engine)
print("Tabela criada com sucesso")
