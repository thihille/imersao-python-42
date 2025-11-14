from pydantic import BaseModel, field_validator, ValidationError
import decimal
import sys
import json


class Account(BaseModel):
    """Modelo de conta com validações personalizadas."""

    name: str
    age: int
    email: str
    balance: decimal.Decimal

    @field_validator("name")
    def name_must_be_string(cls, v):
        if not isinstance(v, str):
            raise ValueError("Nome deve ser uma string.")
        return v

    @field_validator("name")
    def name_must_not_be_empty(cls, v):
        if not v.strip():
            raise ValueError("Nome não pode ser vazio.")
        return v

    @field_validator("name")
    def name_must_be_long_enough(cls, v):
        if len(v) < 3:
            raise ValueError("Nome deve ter pelo menos 3 caracteres.")
        return v

    @field_validator("age", mode="before")
    def age_must_be_integer(cls, v):
        if not isinstance(v, int):
            raise ValueError("Idade deve ser um número inteiro.")
        return v

    @field_validator("age")
    def age_must_be_positive(cls, v):
        if v <= 0:
            raise ValueError("Idade deve ser um número positivo.")
        return v

    @field_validator("age")
    def age_must_be_adult(cls, v: int):
        if not (1 <= v <= 120):
            raise ValueError("Idade deve ser entre 1 e 120 anos.")
        return v

    @field_validator("email")
    def email_must_contain_at_symbol(cls, v):
        if "@" not in v:
            raise ValueError('Email deve conter o símbolo "@".')
        return v

    @field_validator("email")
    def email_must_be_string(cls, v):
        if not isinstance(v, str):
            raise ValueError("Email deve ser uma string.")
        return v

    @field_validator("balance", mode="before")
    def balance_must_be_decimal(cls, v):
        try:
            return decimal.Decimal(str(v))
        except Exception:
            raise ValueError("Balance deve ser um número decimal.")

    @field_validator("balance")
    def balance_must_be_non_negative(cls, v):
        if v < 0:
            raise ValueError("Balance não pode ser negativo.")
        return v

    @field_validator("balance")
    def balance_must_have_two_decimal_places(cls, v):
        if v.as_tuple().exponent < -2:
            raise ValueError("Balance deve ter no máximo duas casas decimais.")
        return v


if __name__ == "__main__":
    # testa se passou o nome do arquivo a ser validado
    if len(sys.argv) != 2:
        print("É obrigatório informar o nome do arquivo")
    else:
        try:
            arquivo = sys.argv[1]
            # Abre o arquivo JSON para leitura
            with open(arquivo, "r", encoding="utf-8") as f:
                dados = json.load(f)
                a = Account(**dados)  # abre o json e passa campo a campo
        except ValidationError as e:
            print(e)
        except Exception as e:
            exception_name = type(e).__name__
            print(f"Erro inesperado: {exception_name}")
