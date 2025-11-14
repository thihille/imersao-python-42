class_3B = {
    "Marine": 9,
    "Jean": 15,
    "Coline": 8,
    "Luc": 9
}
class_3C = {
    "Quentin": 17,
    "Julie": 15,
    "Marc": 8,
    "Stephanie": 13
}

class_3D: dict[str, int] = {}

def average(dicionario: dict[str, int]) -> float:
    
    """
    Método calcula a média dos alunos e retorna a média da turma
    """
    
    if not dicionario:
        return 0
    return float(sum(dicionario.values()) / len(dicionario))

print(f"Average for class 3B: {average(class_3B)}.")
print(f"Average for class 3C: {average(class_3C)}.")
# Pode acontecer problema no ruff check no print abaixo na hora da validação devido o valor.
print(f"Average for class 3D: {average(class_3D)}.")

# ================================================================== DOC
### Iniciar python3 interativo
# ?> python3

### Executar via Python interativo
# >>> from help_your_professor import average

### Executar as deps de validação
# (virtual_env) ?> ruff check
# (virtual_env) ?> mypy --strict .
