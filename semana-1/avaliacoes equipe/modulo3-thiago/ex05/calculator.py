from typing import Any

def add(num1: int, num2: int) -> int:
    """
    Calcular soma de 2 números inteiros
    """
    try:
        return num1 + num2
    except Exception as e:
        raise ValueError(f"Erro na funçao add: {type(e).__name__}")


def subtract(num1: int, num2: int) -> int:
    """
    Calcular a subtração de 2 números inteiros
    """
    try:
        return num1 - num2
    except Exception as e:
        raise ValueError(f"Erro: def subtract: {type(e).__name__}")


def multiply(num1: int, num2: int) -> int:
    """
    Faz a multiplicação de dois números inteiros
    """
    try:
        return num1 * num2
    except Exception as e:
        raise ValueError(f"Erro: def multiply: {type(e).__name__}")


def divide(num1: int, num2: int) -> float:
    """
    Realiza a divisão de dois números inteiros.
    """

    if num2 == 0:
        raise ValueError("Cannot divide by zero")
    try:
        return num1 / num2
    except Exception as e:
        raise ValueError(f"Erro: def multiply: {type(e).__name__}")


def power(base: int, exponent: int) -> Any:
    """
    Calcula a potência de dois números inteiros
    """
    try:
        return base ** exponent
    except Exception as e:
        raise ValueError(f"Erro: def power: {type(e).__name__}")
