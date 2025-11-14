import sys
    
if __name__ == "__main__":

    if len(sys.argv) > 2:
        
        print("Uso: python read_file.py <nome_do_arquivo>")
        sys.exit(1)
        
    nome_arquivo = sys.argv[1]

    try:
        with open(nome_arquivo, 'r') as arquivo:
            conteudo = arquivo.read()
            print(conteudo)
    
    except FileNotFoundError:
        print(f'Arquivo: "{nome_arquivo}" não encontrado.')
        
    except IsADirectoryError:
        print(f'O caminho especificado é um diretório: {nome_arquivo}')

    except Exception as e:
        print(f'Ocorreu um erro inesperado: {type(e).__name__}')

# ================================================================== DOC
### Quando o arquivo não é encontrado
# ?> python3 read_file.py ./unknown_file.txt
# Erro: Arquivo "nome do arquivo" não encontrado.

### Quando o argumento é um diretório
# ?> python3 read_file.py /bin/
# Erro: O argumento enviado é um diretório.

### Quando você cria um arquivo e remove as suas permissões de acesso:
# ?> touch forbidden.txt && chmod 000 forbidden.txt
# ?> python3 read_file.py forbidden.txt
# Erro inesperado: PermissionError

### Cria um arquivo com codificação inválida
# ?> echo '\x80abc' > invalid.txt
# ?> python3 read_file.py invalid.txt
# Erro inesperado: UnicodeDecodeError
    