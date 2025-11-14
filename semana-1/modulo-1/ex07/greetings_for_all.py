# Exercicio 07 do modulo 01 - imersao em python
# Autor: Claudia Mazoni
# Data : 27/10/2025

# Definicao da funçao
def greeting(name: str = "42") -> None:
    """
    recebe um nome e apresenta uma congratulaçao ou retorna uma mensagem padrao,
    se nao passarem nenhum parametro
    """

    # Imprime a congratulaçao
    print("Hello", name)