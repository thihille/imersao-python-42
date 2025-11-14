from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
from database import engine

print("Criando as tabelas com o comando 'python3 models.py'")
Base = declarative_base()

class Account(Base):
    __tablename__ = "accounts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)

    # Relacionamento com operações
    operations = relationship("Operation", back_populates="account", cascade="all, delete-orphan")


class Operation(Base):
    __tablename__ = "operations"

    id = Column(Integer, primary_key=True, index=True)
    account_id = Column(Integer, ForeignKey("accounts.id"), nullable=False)
    description = Column(String, nullable=False)
    value = Column(Integer, nullable=False)

    account = relationship("Account", back_populates="operations")


# Cria as tabelas caso não existam
Base.metadata.create_all(bind=engine)
print("Tabelas criada com sucesso")
