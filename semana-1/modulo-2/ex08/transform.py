import sys
def square_even_numbers(value: list[int]) -> list[int]:
    """
    Método que retorna uma lista de inteiros e quando for par, transforma o valor ao quadrado
    """
    
    # retorna uma lista com valores ao quadrado dos numeros pares
    return [n**2 for n in value if n % 2 == 0]
    

if __name__ == "__main__":
    
    if len(sys.argv) > 1:
        pega_valores = square_even_numbers(list(map(int, sys.argv[1].split())))
        
        print("Squared evens:", pega_valores)
    else:
        print(None)
        
    
    