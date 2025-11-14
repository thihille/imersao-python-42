import sys


def conversaoFloat(numero: int) -> None:
    """ Funcao que realiza a conversao de um numero inteiro para um float, e tambem faz o tratamento quando receber não numerico."""
    print(float(numero))


if __name__ == "__main__":
    if len(sys.argv) == 1:
        print("No arguments received.")
    else:
        try:
            conversaoFloat(int(sys.argv[1]))
        except ValueError:
            print("conversion impossible")
        except Exception as error:
            print(f"Error occured:{error}")
