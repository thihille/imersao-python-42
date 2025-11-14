import pytest
from fastapi.testclient import TestClient
from api import app
from database import SessionLocal
from models import Account

client = TestClient(app)

# Limpa a tabela Accounts antes e depois de cada teste
@pytest.fixture(autouse=True)
def clear_accounts():
    db = SessionLocal()
    try:
        db.query(Account).delete()
        db.commit()
        yield
    finally:
        db.query(Account).delete()
        db.commit()
        db.close()


# Fixture para criar uma conta temporária
@pytest.fixture
def create_account():
    def _create(name: str, email: str):
        db = SessionLocal()
        account = Account(name=name, email=email)
        db.add(account)
        db.commit()
        db.refresh(account)
        db.close()
        return account

    return _create


def test_create_account_success():
    
    """
        201 Conta criada com sucesso
    """
    payload = {"name": "Maria Silva", "email": "maria@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Maria Silva"
    assert data["email"] == "maria@example.com"
    assert "id" in data


def test_create_account_conflict(create_account):
    """
    409 Conflito ao tentar criar uma conta com e-mail já existente.
    """
    # Cria uma conta existente usando a fixture
    create_account(name="João", email="joao@example.com")

    # Tenta criar a mesma conta via API
    payload = {"name": "João", "email": "joao@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "Conta já existe com este e-mail"
