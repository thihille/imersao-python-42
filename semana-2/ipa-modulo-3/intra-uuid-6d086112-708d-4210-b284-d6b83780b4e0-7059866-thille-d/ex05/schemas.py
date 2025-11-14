from pydantic import BaseModel, EmailStr, ConfigDict
from typing import List


# -------------------------
# Schemas de Operation
# -------------------------

class OperationBase(BaseModel):
    description: str
    value: int


class OperationCreate(OperationBase):
    """Schema usado na criação de novas operações"""
    pass


class Operation(OperationBase):
    id: int

    model_config: ConfigDict = ConfigDict(from_attributes=True)


# -------------------------
# Schemas de Account
# -------------------------

class AccountBase(BaseModel):
    name: str
    email: EmailStr


class AccountCreate(AccountBase):
    """Schema usado na criação de novas contas"""
    pass


class Account(AccountBase):
    id: int

    model_config: ConfigDict = ConfigDict(from_attributes=True)


class AccountWithOperations(Account):
    """Schema que inclui uma lista de operações associadas à conta"""
    operations: List[Operation] = []

    model_config: ConfigDict = ConfigDict(from_attributes=True)
