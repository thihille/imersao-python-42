import httpx


def do_GET():
    """Envia uma requisição GET"""
    url = "https://assets.breatheco.de/apis/fake/sample/project1.php"
    try:
        response = httpx.get(url)
        response.raise_for_status()  # lança erro se o status >= 400
        return response.json()
    except httpx.HTTPStatusError as e:
        print(f"Erro HTTP: {e.response.status_code} - {e.response.text}")
    except httpx.RequestError as e:
        print(f"Erro de conexão: {e}")


# Testando
if __name__ == "__main__":
    resultado = do_GET()
    if resultado:
        nome = resultado["name"]
        imagem = resultado["images"][0]
        print(f"Projeto: '{nome}', Imagem: '{imagem}'")

