import pytest
import decimal
from pydantic import ValidationError
from validate import Account

# =============================
# TESTES DE SUCESSO
# =============================


def test_account_valid_data():
    acc = Account(
        name="João Silva",
        age=30,
        email="joao@example.com",
        balance=decimal.Decimal("100.00"),
    )
    assert acc.name == "João Silva"
    assert acc.age == 30
    assert acc.email == "joao@example.com"
    assert acc.balance == decimal.Decimal("100.00")


# =============================
# TESTES DE NAME
# =============================


def test_name_not_int():
    with pytest.raises(ValidationError, match="Input should be a valid string"):
        Account(name=123, age=30, email="a@b.com", balance=decimal.Decimal("10.00"))


def test_name_empty():
    with pytest.raises(ValidationError, match="Nome não pode ser vazio"):
        Account(name="  ", age=30, email="a@b.com", balance=decimal.Decimal("10.00"))


def test_name_too_short():
    with pytest.raises(ValidationError, match="Nome deve ter pelo menos 3 caracteres"):
        Account(name="Jo", age=30, email="a@b.com", balance=decimal.Decimal("10.00"))


# =============================
# TESTES DE AGE
# =============================


def test_age_not_integer():
    with pytest.raises(ValidationError, match="dade deve ser um número inteiro."):
        Account(
            name="Maria",
            age="30",
            email="maria@ex.com",
            balance=decimal.Decimal("50.00"),
        )


def test_age_negative():
    with pytest.raises(ValidationError, match="Idade deve ser um número positivo"):
        Account(
            name="Maria", age=-5, email="maria@ex.com", balance=decimal.Decimal("50.00")
        )


def test_age_out_of_range():
    with pytest.raises(ValidationError, match="Idade deve ser entre 1 e 120 anos"):
        Account(
            name="Maria",
            age=150,
            email="maria@ex.com",
            balance=decimal.Decimal("50.00"),
        )


# =============================
# TESTES DE EMAIL
# =============================


def test_email_without_at_symbol():
    with pytest.raises(ValidationError, match="Email deve conter o símbolo"):
        Account(
            name="Ana",
            age=25,
            email="ana.example.com",
            balance=decimal.Decimal("50.00"),
        )


def test_email_not_string():
    with pytest.raises(ValidationError, match="Input should be a valid string"):
        Account(name="Ana", age=25, email=12345, balance=decimal.Decimal("50.00"))


# =============================
# TESTES DE BALANCE
# =============================


def test_balance_not_decimal():
    with pytest.raises(ValidationError, match="Balance deve ser um número decimal"):
        Account(name="Carlos", age=25, email="carlos@ex.com", balance="ab")


def test_balance_negative():
    with pytest.raises(ValidationError, match="Balance não pode ser negativo"):
        Account(
            name="Carlos",
            age=25,
            email="carlos@ex.com",
            balance=decimal.Decimal("-1.00"),
        )


def test_balance_too_many_decimal_places():
    with pytest.raises(
        ValidationError, match="Balance deve ter no máximo duas casas decimais"
    ):
        Account(
            name="Carlos",
            age=25,
            email="carlos@ex.com",
            balance=decimal.Decimal("10.999"),
        )
