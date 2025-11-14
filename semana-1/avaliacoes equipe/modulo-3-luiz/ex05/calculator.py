from typing import Any


def add(num1: int, num2: int) -> int:
    """Funçao responsavel por calcular adição dois numeros inteiros."""
    try:
        return num1 + num2
    except Exception as e:
        raise ValueError(f"Erro na funçao add: {type(e).__name__}")


def subtract(num1: int, num2: int) -> int:
    """Funçao responsavel por realizar a subtração de dois numeros inteiros."""
    try:
        return num1 - num2
    except Exception as e:
        raise ValueError(f"Erro na funçao subtract: {type(e).__name__}")


def multiply(num1: int, num2: int) -> int:
    """Funçao responsavel por realizar a multiplicacao de dois numeros inteiros."""
    try:
        return num1 * num2
    except Exception as e:
        raise ValueError(f"Erro na funçao multiply: {type(e).__name__}")


def divide(num1: int, num2: int) -> float:
    """Funçao responsavel por realizar a divisao de dois inteiros."""

    if num2 == 0:
        raise ValueError("Cannot divide by zero")
    try:
        return num1 / num2
    except Exception as e:
        raise ValueError(f"Erro na funçao multiply: {type(e).__name__}")


def power(base: int, exponent: int) -> Any:
    """Funçao que calcula a potencia de dois inteiros"""
    try:
        return base**exponent
    except Exception as e:
        raise ValueError(f"Erro na funçao power: {type(e).__name__}")
