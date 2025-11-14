import sys

def is_positive(numero: int) -> bool:
    """
    Método que recebe um valor do tipo int e verifica se é positivo ou negativo.

    Parâmetros: número recebe um valor int

    Retorno: printa um valor do tipo booleano
    """
    return numero > 0

if __name__ == "__main__":
    
    # recupere o valor digitado no terminal via sys.argv[1:]
    values_prompt = sys.argv[1:]

    # varre todos os valores de sys.args[1:]
    # transforma o valor em int
    # printa cada valor digitado
    for val in values_prompt:
        value = int(val)
        print(is_positive(value))
    