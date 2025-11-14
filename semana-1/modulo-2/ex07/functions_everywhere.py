import sys 

def downcase_it(palavra: str) -> str:
    """
    Método downcase_it que valida se deve chamar o método shrink ou enlarge, converte para lower e retorna o resultado.
    """
    if len(palavra) > 7:
        palavra = shrink(str(palavra.lower()))
    else:
        palavra = enlarge(str(palavra.lower()))
    
    return palavra

def shrink(palavra: str) -> str:
    """ 
    Método que recebe uma string como parâmetro e retorna os primeiros oito caracteres.
    """
    
    return palavra[:8]

def enlarge(palavra: str) -> str:
    """ 
    Método enlarge que recebe um parâmetro e se necessário, complementa com Z até 8 caracteres.
    """
    
    return str(palavra + ('Z' * 8))[:8]

if __name__ == "__main__":
    
    # pega todos os valores recebidos por sys.argv depois do nome do arquivo, 
    # e passa para a validação e loop abaixo:
    
    valor = sys.argv[1:]
    
    if len(valor):
        for val in valor:
            print(downcase_it(val))
    else:
        print(None)
            