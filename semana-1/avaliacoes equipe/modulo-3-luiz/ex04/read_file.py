import sys


def ler_arquivo(arquivo: str) -> None:
    """Funcao responsavel por ler um arquivo e imprimir o resultado na tela com o conteudo do arquivo."""

    try:
        with open(arquivo, "r") as file:
            conteudo = file.read()
            print(f"Conteúdo do arquivo '{arquivo}':\n")
            print(conteudo)
    except FileNotFoundError:
        print("Erro: Arquivo não encontrado.")
    except IsADirectoryError:
        print("Erro: O argumento enviado é um diretório.")
    except Exception as e:
        # Trata outras exceções inesperadas
        print(f"Erro inesperado: {type(e).__name__}")


# Ponto de entrada do script
if __name__ == "__main__":
    # Verifica se o nome do arquivo foi passado como argumento

    if len(sys.argv) == 1:
        print("Falta informar o argumento sendo o nome do arquivo.")
        sys.exit(1)

    # O nome do arquivo é o segundo argumento na lista sys.argv
    dados = sys.argv[1]

    ler_arquivo(dados)


# Validação
#
# python3 read_file.py ./unknown_file.txt
# python3 read_file.py /bin/
# touch forbidden.txt && chmod 000 forbidden.txt
# python3 read_file.py forbidden.txt
# echo '\x80abc' > invalid.txt
# python3 read_file.py invalid.txt
# echo 'Luiz Henrique' > valid.txt
# python3 read_file.py valid.txt
