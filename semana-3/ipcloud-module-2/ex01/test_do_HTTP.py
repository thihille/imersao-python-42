# instalar as dependencias pip install pytest pytest-mock httpx
import pytest
import httpx
from unittest.mock import MagicMock
from do_HTTP import do_GET, do_POST


@pytest.fixture
def mock_get_success(mocker):
    """Mocka uma resposta bem-sucedida para httpx.get"""
    mock_response = MagicMock()
    mock_response.status_code = 200
    mock_response.json.return_value = {"id": 1, "title": "mocked post"}
    mock_response.raise_for_status.return_value = None
    mocker.patch("httpx.get", return_value=mock_response)
    return mock_response


@pytest.fixture
def mock_post_success(mocker):
    """Mocka uma resposta bem-sucedida para httpx.post"""
    mock_response = MagicMock()
    mock_response.status_code = 201
    mock_response.json.return_value = {
        "id": 101,
        "title": "foo",
        "body": "bar",
        "userId": 1,
    }
    mock_response.raise_for_status.return_value = None
    mocker.patch("httpx.post", return_value=mock_response)
    return mock_response


def test_do_GET_sucesso(mock_get_success):
    """teste de GET com sucesso"""
    response = do_GET()
    assert response.status_code == 200
    assert response.json() == {"id": 1, "title": "mocked post"}


def test_do_POST_sucesso(mock_post_success):
    """teste de POST com sucesso"""
    response = do_POST()
    assert response.status_code == 201
    body = response.json()
    assert body["title"] == "foo"
    assert body["userId"] == 1


def test_do_GET_erro_status(mocker):
    """Simula um erro HTTP (status >= 400)"""
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "Erro HTTP", request=None, response=MagicMock(status_code=404, text="Not Found")
    )
    mocker.patch("httpx.get", return_value=mock_response)

    # O teste verifica que a função trata o erro e não lança exceção
    result = do_GET()
    assert result is None


def test_do_POST_erro_conexao(mocker):
    """Simula um erro de conexão"""
    mocker.patch("httpx.post", side_effect=httpx.RequestError("Falha de conexão"))
    result = do_POST()
    assert result is None
