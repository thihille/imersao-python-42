from typing import List
from pydantic import BaseModel, EmailStr, ConfigDict

# schemas.py: Definições dos esquemas usados para entrada/saída de sua API.

class AccountBase(BaseModel):
    name: str
    email: EmailStr

class AccountCreate(AccountBase):
    pass

class Account(AccountBase):
    id: int
    model_config: ConfigDict = ConfigDict(from_attributes=True)

class AccountWithOperations(Account):
    operations: List = []
    model_config: ConfigDict = ConfigDict(from_attributes=True)
    email: EmailStr