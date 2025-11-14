import sys

def downcase_it(valor: str) -> str:
    """
    Função que transforma "valor" vazio como None, ou valor preenchido transformado em uppercase,
    """
    return str.lower(valor)

if __name__ == '__main__':
    if len(sys.argv) > 1:
        for arg in sys.argv[1:]:
            print(downcase_it(arg))
    else:
        print(None)
        