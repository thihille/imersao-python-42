default_person =  {
    "jean": "valjean",
    "grace": "hopper",
    "xavier": "niel",
    "fifi": "brindacier"
}

pessoas = {
    "thiago":"hille",
    "nubia": "hille",
    "guilherme": "hille"
}

def format_names(dicionario: dict[str, str] = default_person) -> list[str]: 
    """
    recebe um dicionario no formato:
    {
        "nome": "sobrenome",
        "outro_nome": "sobrenome"
    }
    """
    
    nomes_completos = []
    
    for nome, sobrenome in dicionario.items():
        nome_formatado = nome.strip().title().capitalize()
        sobrenome_formatado = sobrenome.strip().title().capitalize()
        nomes_completos.append(f"{nome_formatado} {sobrenome_formatado}")
    
    return nomes_completos

print(format_names(pessoas))

# ================================================================== DOC
### Iniciar python3 interativo
# ?> python3
# >>>

### Executar via Python interativo
# >>> from namebook import format_names
# >>> format_names()

### Executar as deps de validação
# (virtual_env) ?> ruff check
# (virtual_env) ?> mypy --strict .
