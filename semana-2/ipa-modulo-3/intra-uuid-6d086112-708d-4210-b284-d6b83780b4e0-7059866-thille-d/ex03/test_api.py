import pytest
from fastapi.testclient import TestClient
from api import app
from database import SessionLocal
from models import Account

client = TestClient(app)


# Fixture para limpar a tabela Account antes e depois de cada teste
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


# -------------------------
# Testes para PUT /accounts
# -------------------------

def test_create_account_success():
    """Criação bem-sucedida de uma conta (retorna 201)."""
    payload = {"name": "Maria Silva", "email": "maria@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Maria Silva"
    assert data["email"] == "maria@example.com"
    assert "id" in data


def test_create_account_conflict(create_account):
    """Tentar criar uma conta com e-mail já existente (retorna 409)."""
    create_account(name="João", email="joao@example.com")
    payload = {"name": "João", "email": "joao@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "Conta já existe com este e-mail"


# -------------------------
# Testes para GET /accounts
# -------------------------

def test_list_accounts_empty():
    """GET /accounts retorna 204 se não houver contas."""
    response = client.get("/accounts")
    assert response.status_code == 204


def test_list_accounts_non_empty(create_account):
    """GET /accounts retorna 200 e lista de contas quando existem."""
    create_account(name="Ana", email="ana@example.com")
    create_account(name="Bruno", email="bruno@example.com")
    response = client.get("/accounts")
    assert response.status_code == 200
    data = response.json()
    assert isinstance(data, list)
    assert len(data) == 2
    names = [acc["name"] for acc in data]
    assert "Ana" in names
    assert "Bruno" in names


# ------------------------------
# Testes para GET /accounts/{id}
# ------------------------------

def test_get_account_not_found():
    """GET /accounts/{id} retorna 404 se a conta não existir."""
    response = client.get("/accounts/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Conta não encontrada"


def test_get_account_success(create_account):
    """GET /accounts/{id} retorna 200 e dados da conta existente."""
    account = create_account(name="Carlos", email="carlos@example.com")
    response = client.get(f"/accounts/{account.id}")
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Carlos"
    assert data["email"] == "carlos@example.com"
    assert "id" in data
    # Verifica se a chave operations existe e está vazia
    assert "operations" in data
    assert data["operations"] == []
