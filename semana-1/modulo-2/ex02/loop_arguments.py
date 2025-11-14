import sys

arguments:list[str] = []

# faça uma varredura em arguments o valor a partir do sys.argv[1], 
# ex: python3 arguments.py hello world
# e printe o valor
argumentos_do_terminal = sys.argv[0:]
for arg in argumentos_do_terminal:
    print(arg)