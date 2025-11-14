# Exercicio 08 do modulo 01 - imersao em python
# Autor: Claudia Mazoni
# Data : 27/10/2025

# Importando a bibioteca cowsay
import cowsay 

# Definicao da funçao
def greeting(name: str = "42") -> None:
    """
    recebe um nome e apresenta uma congratulaçao ou retorna uma mensagem padrao,
    se nao passarem nenhum parametro
    """


    # Imprime a congratulaçao
    cowsay.cow(f"Hello {name}")

    cowsay.tux(f"Hello {name}")