import sys

def validateStr(palavra: str) -> dict[str, bool]:
    """
    Validar a string nos formatos abaixo:
    """
    if isinstance(palavra, str) and len(palavra) > 0:
        return {
            "São maiusculas?": palavra.isupper(),
            "\rÉ numérico?": palavra.isnumeric(),
            "\rÉ ascii? ": palavra.isascii(),
            "É alfanumérico?": palavra.replace(" ", "").isalnum() and palavra.isascii()
        }
    return {}

if __name__ == "__main__":
    
    # recupere o valor digitado no terminal via sys.argv[1:]
    values_prompt = sys.argv[1:]
    
    if len(values_prompt) > 0:
        palavra = " ".join(values_prompt)
        resultados = validateStr(palavra)
        print(f"\nValidação da palavra: {palavra}\n")
        for chave, valor in resultados.items():
            print(f"{chave} {valor}")

    else:
        print("Por favor informe um nome")