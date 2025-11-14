import httpx
from response import do_GET

# Como rodar os testes?
# Instale as dependências:
# pip install pytest pytest-mock httpx


def test_status_200(mocker):
    mocker.patch("httpx.get", return_value=httpx.Response(200))
    assert do_GET("https://exemplo.com") == "200 OK"


def test_status_400(mocker):
    mocker.patch("httpx.get", return_value=httpx.Response(400))
    assert do_GET("https://exemplo.com") == "400 Bad Request"


def test_status_404(mocker):
    mocker.patch("httpx.get", return_value=httpx.Response(404))
    assert do_GET("https://exemplo.com") == "404 Not Found"


def test_status_500(mocker):
    mocker.patch("httpx.get", return_value=httpx.Response(500))
    assert do_GET("https://exemplo.com") == "500 Internal Server Error"


def test_status_outro(mocker):
    mocker.patch("httpx.get", return_value=httpx.Response(418))  # I'm a teapot
    assert do_GET("https://exemplo.com") == "Erro inesperado: 418"


def test_request_error(mocker):
    mocker.patch("httpx.get", side_effect=httpx.RequestError("Erro de conexão"))
    assert do_GET("https://exemplo.com") == "Erro: falha na conexão"


def test_exception_generica(mocker):
    mocker.patch("httpx.get", side_effect=Exception("Falha geral"))
    assert do_GET("https://exemplo.com") == "Erro inesperado: Falha geral"
