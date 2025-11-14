from pydantic import BaseModel, EmailStr, ConfigDict
from typing import List


class OperationBase(BaseModel):
    description: str
    value: int


class Operation(OperationBase):
    id: int

    model_config: ConfigDict = ConfigDict(from_attributes=True)


class AccountBase(BaseModel):
    name: str
    email: EmailStr


class AccountCreate(AccountBase):
    pass


class Account(AccountBase):
    id: int
    model_config: ConfigDict = ConfigDict(from_attributes=True)


class AccountWithOperations(Account):
    operations: List[Operation] = []
    model_config: ConfigDict = ConfigDict(from_attributes=True)
    email: EmailStr
