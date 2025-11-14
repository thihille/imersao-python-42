def format_names(nomes_dict: dict[str, str]) -> list[str]:
    """
    Formata nomes a partir de um dicionário e retorna uma lista de nomes completos.
    """
    nomes_completos = []
    for nome, sobrenome in nomes_dict.items():
        nome_completo = f"{nome.capitalize()} {sobrenome.capitalize()}"
        nomes_completos.append(nome_completo)
    return nomes_completos


# --> Validação
# from namebook import format_names
#
# persons = {"jean": "valjean", "grace": "hopper", "xavier": "niel", "fifi": "brindacier"}
#
# format_names(persons)