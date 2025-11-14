import httpx
import sys


def do_GET(url: str) -> str:
    """Retorna uma mensagem baseada no status_code de uma URL."""
    try:
        response = httpx.get(url)
        status_messages = {
            200: "200 OK",
            400: "400 Bad Request",
            404: "404 Not Found",
            500: "500 Internal Server Error",
        }

        return status_messages.get(
            response.status_code, f"Erro inesperado: {response.status_code}"
        )

    except httpx.RequestError:
        return "Erro: falha na conexão"

    except Exception as e:
        return f"Erro inesperado: {str(e)}"


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Uso: python script.py <url>")
        sys.exit(1)

    url = sys.argv[1]
    resultado = do_GET(url)
    print(resultado)
