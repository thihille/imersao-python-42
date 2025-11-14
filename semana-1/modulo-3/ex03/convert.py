
import sys

def convert(numero: int) -> float:
    """
    Método que recebe um valor do tipo int e converte em float.
    """
    return float(numero)

if __name__ == "__main__":
    
    try:
        numero = int(sys.argv[1])
        
        if numero == 0:
            print(numero)
        else:
            print(convert(numero))
        
    except ValueError:
        # ValueError: argumento invalido
        print(ValueError("conversion impossible"))
        
# ================================================================== DOC
### Executando em ambiente virtual
# (virtual_env) ?> python3 convert.py ABC
# (virtual_env) ?> python3 convert.py 3
# (virtual_env) ?> python3 convert.py 0

### Executar as deps de validação
# (virtual_env) ?> ruff check
# (virtual_env) ?> mypy --strict .