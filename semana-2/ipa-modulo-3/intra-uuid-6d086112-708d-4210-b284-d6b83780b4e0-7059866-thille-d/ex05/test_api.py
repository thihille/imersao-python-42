import pytest
from fastapi.testclient import TestClient
from api import app
from database import SessionLocal
from models import Account, Operation

client = TestClient(app)


# -------------------------
# Fixtures
# -------------------------

@pytest.fixture(autouse=True)
def clear_accounts():
    db = SessionLocal()
    try:
        db.query(Operation).delete()
        db.query(Account).delete()
        db.commit()
        yield
    finally:
        db.query(Operation).delete()
        db.query(Account).delete()
        db.commit()
        db.close()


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
# Testes de contas
# -------------------------

def test_create_account_success():
    payload = {"name": "Maria Silva", "email": "maria@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == "Maria Silva"
    assert data["email"] == "maria@example.com"
    assert "id" in data
    assert data["operations"] == []


def test_create_account_conflict(create_account):
    create_account(name="João", email="joao@example.com")
    payload = {"name": "João", "email": "joao@example.com"}
    response = client.put("/accounts", json=payload)
    assert response.status_code == 409
    assert response.json()["detail"] == "Conta já existe com este e-mail"


# -------------------------
# Testes de operações
# -------------------------

def test_add_operation_account_not_found():
    payload = {"description": "Depósito", "value": 100}
    response = client.post("/accounts/999/operations", json=payload)
    assert response.status_code == 404
    assert response.json()["detail"] == "Conta não encontrada"


def test_add_operation_success(create_account):
    account = create_account(name="Diego", email="diego@example.com")
    payload = {"description": "Depósito", "value": 100}
    response = client.post(f"/accounts/{account.id}/operations", json=payload)
    assert response.status_code == 201
    data = response.json()
    assert data["description"] == "Depósito"
    assert data["value"] == 100
    assert "id" in data


def test_list_operations_account_not_found():
    response = client.get("/accounts/999/operations")
    assert response.status_code == 404
    assert response.json()["detail"] == "Conta não encontrada"


def test_list_operations_no_content(create_account):
    account = create_account(name="Eduardo", email="eduardo@example.com")
    response = client.get(f"/accounts/{account.id}/operations")
    assert response.status_code == 204


def test_list_operations_success(create_account):
    account = create_account(name="Fernanda", email="fernanda@example.com")
    client.post(f"/accounts/{account.id}/operations", json={"description": "Compra", "value": 50})
    client.post(f"/accounts/{account.id}/operations", json={"description": "Venda", "value": 150})

    response = client.get(f"/accounts/{account.id}/operations")
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    descriptions = [op["description"] for op in data]
    assert "Compra" in descriptions
    assert "Venda" in descriptions


# -------------------------
# Testes de DELETE /accounts/:id
# -------------------------

def test_delete_account_not_found():
    """Tentar deletar uma conta inexistente deve retornar 404"""
    response = client.delete("/accounts/999")
    assert response.status_code == 404
    assert response.json()["detail"] == "Conta não encontrada"


def test_delete_account_success(create_account):
    """Deletar uma conta existente deve retornar 204"""
    account = create_account(name="Lívia", email="livia@example.com")

    # Adiciona uma operação só para garantir que operações também sejam deletadas
    client.post(f"/accounts/{account.id}/operations", json={"description": "Depósito", "value": 200})

    response = client.delete(f"/accounts/{account.id}")
    assert response.status_code == 204

    # Verifica que conta e operações foram realmente removidas do banco
    db = SessionLocal()
    acc = db.query(Account).filter(Account.id == account.id).first()
    ops = db.query(Operation).filter(Operation.account_id == account.id).all()
    db.close()

    assert acc is None
    assert ops == []
