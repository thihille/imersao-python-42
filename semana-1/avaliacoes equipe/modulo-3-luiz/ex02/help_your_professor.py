# def format_names(nomes_dict: dict[str, str]) -> list[str]:
#     """
#     Formata nomes a partir de um dicionário e retorna uma lista de nomes completos.
#     """
#     nomes_completos = []
#     for nome, sobrenome in nomes_dict.items():
#         nome_completo = f"{nome.capitalize()} {sobrenome.capitalize()}"
#         nomes_completos.append(nome_completo)
#     return nomes_completos




def average(notas_turma: dict[str, float]) -> float:
  """
  Calcula a média das notas de uma turma.

  Args:
    notas_turma: Um dicionário onde as chaves são os nomes dos alunos
                 e os valores são as notas.

  Returns:
    A média das notas da turma como um float.
    Retorna 0.0 se o dicionário estiver vazio para evitar divisão por zero.
  """
  if not notas_turma:
    return 0
  
  total_notas = sum(notas_turma.values())
  numero_alunos = len(notas_turma)
  
  media = total_notas / numero_alunos
  
  return media

# --> Validação
# from help_your_professor import average

# class_3B = {"marine": 18,"jean": 15, "coline": 8, "luc": 9 }
# class_3C = {"quentin": 17, "julie": 15, "marc": 8, "stephanie": 13 }
# class_3D = { "Luiz": 0, "Kely": 1 }
# class_3E = { }

# print(f"Average for class 3B: {average(class_3B)}.")
# print(f"Average for class 3C: {average(class_3C)}.")