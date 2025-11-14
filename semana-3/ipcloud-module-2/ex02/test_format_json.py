import httpx
from unittest.mock import MagicMock
from format_json import do_GET


def test_do_GET_sucesso(mocker):
    """Deve retornar um dicionário JSON quando a requisição for bem-sucedida."""
    fake_response = MagicMock()
    fake_response.raise_for_status.return_value = None
    fake_response.json.return_value = {
        "name": "Fake Project",
        "images": ["https://example.com/image.png"],
    }

    mocker.patch("httpx.get", return_value=fake_response)

    result = do_GET()
    assert isinstance(result, dict)
    assert result["name"] == "Fake Project"
    assert "images" in result


def test_do_GET_erro_http(mocker, capsys):
    """Deve capturar um erro HTTP e retornar None."""
    mock_response = MagicMock()
    mock_response.raise_for_status.side_effect = httpx.HTTPStatusError(
        "Erro HTTP", request=None, response=MagicMock(status_code=404, text="Not Found")
    )
    mocker.patch("httpx.get", return_value=mock_response)

    result = do_GET()
    captured = capsys.readouterr()
    assert result is None
    assert "Erro HTTP: 404 - Not Found" in captured.out


def test_do_GET_erro_conexao(mocker, capsys):
    """Deve capturar um erro de conexão e retornar None."""
    mocker.patch("httpx.get", side_effect=httpx.RequestError("Falha de conexão"))

    result = do_GET()
    captured = capsys.readouterr()
    assert result is None
    assert "Erro de conexão" in captured.out
