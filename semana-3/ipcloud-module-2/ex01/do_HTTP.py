import httpx


def do_GET():
    """Envia uma requisição GET"""
    url = "https://jsonplaceholder.typicode.com/posts/1"
    try:
        response = httpx.get(url)
        response.raise_for_status()  # lança erro se o status >= 400
        return response
    except httpx.HTTPStatusError as e:
        print(f"Erro HTTP: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        print(f"Erro de conexão: {e}")


def do_POST():
    """Envia uma requisição POST"""
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {"title": "foo", "body": "bar", "userId": 1, "id": 101}
    try:
        response = httpx.post(url, json=data)
        response.raise_for_status()  # lança erro se o status >= 400
        return response
    except httpx.HTTPStatusError as e:
        print(f"Erro HTTP: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        print(f"Erro de conexão: {e}")


# Testando via programa
if __name__ == "__main__":
    resultado = do_GET()
    if resultado:
        print(resultado.status_code, resultado.json())
    resultado = do_POST()
    if resultado:
        print(resultado.status_code, resultado.json())
