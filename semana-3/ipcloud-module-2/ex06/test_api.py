from fastapi.testclient import TestClient
import pytest
from api import app  # substitua 'main' pelo nome do seu arquivo principal

client = TestClient(app)


def test_get_root():
    """
    Testa a rota GET / e verifica se retorna 200 com a mensagem correta.
    """
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"message": "Bem-vindo à minha API!"}


def test_post_valido():
    """
    Testa a rota POST / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post("/", json={"nome": "João", "descricao": "Teste"})
    assert response.status_code == 201
    assert response.json()["mensagem"] == "Dados recebidos com sucesso"
    assert response.json()["dados"]["nome"] == "João"


def test_post_sem_nome():
    """
    Testa a rota POST / sem o campo 'nome'.
    Deve retornar 400 com mensagem de erro.
    """
    response = client.post("/", json={"descricao": "Sem nome"})
    assert response.status_code == 400
    assert response.json()["detail"] == "Campo 'nome' é obrigatório"

@pytest.mark.filterwarnings("ignore::DeprecationWarning")
def test_post_json_invalido():
    """
    Testa a rota POST / com corpo inválido (não JSON).
    Deve retornar 422 por erro de validação automática do FastAPI.
    """
    response = client.post(
        "/", data="isso não é json", headers={"Content-Type": "application/json"}
    )
    assert response.status_code == 422


def test_get_info():
    """
    Testa a rota GET /info e verifica se retorna hora e versão do Python.
    """
    response = client.get("/info")
    assert response.status_code == 200
    body = response.json()
    assert "now" in body
    assert "version" in body


def test_post_create_valido():
    """
    Testa a rota POST create / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post(
        "/create",
        json={"name": "João", "age": 30, "email": "jao@ex.com", "balance": 100.00},
    )
    assert response.status_code == 201
    assert response.json()["mensagem"] == "Dados recebidos com sucesso"
    assert response.json()["dados"]["name"] == "João"


def test_post_create_sem_name():
    """
    Testa a rota POST create / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post(
        "/create", json={"age": 30, "email": "jao@ex.com", "balance": 100.00}
    )
    assert response.status_code == 422


def test_post_create_sem_age():
    """
    Testa a rota POST create / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post(
        "/create", json={"name": "João", "email": "jao@ex.com", "balance": 100.00}
    )
    assert response.status_code == 422


def test_post_create_sem_email():
    """
    Testa a rota POST create / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post(
        "/create", json={"name": "João", "age": 30, "balance": 100.00}
    )
    assert response.status_code == 422


def test_post_create_sem_balance():
    """
    Testa a rota POST create / com JSON válido.
    Deve retornar 201 e incluir os dados enviados.
    """
    response = client.post(
        "/create", json={"name": "João", "age": 30, "email": "jao@ex.com"}
    )
    assert response.status_code == 422
