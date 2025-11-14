from fastapi import FastAPI, HTTPException, Depends, Response
from sqlalchemy.orm import Session
from database import get_db
from models import Account as AccountModel, Operation as OperationModel
from schemas import AccountCreate, AccountWithOperations, Operation as OperationSchema, OperationBase

tags_metadata = [
    {
        "name": "👤 Contas",
        "description": "Endpoints de controle de Contas",
    },
    {
        "name": "💳 Operações",
        "description": "Endpoints de Operações referentes a uma Conta específica"
    }
]

app = FastAPI(
    title="NingiPoints API",
    version="1.0.0",
    openapi_tags=tags_metadata,
)

@app.put("/accounts", response_model=AccountWithOperations, status_code=201, tags=["👤 Contas"])
def create_account(account: AccountCreate, db: Session = Depends(get_db)):
    existing = db.query(AccountModel).filter(AccountModel.email == account.email).first()
    if existing:
        raise HTTPException(status_code=409, detail="Conta já existe com este e-mail")

    new_account = AccountModel(name=account.name, email=account.email)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    return new_account


@app.get("/accounts", response_model=list[AccountWithOperations], tags=["👤 Contas"])
def list_accounts(db: Session = Depends(get_db)):
    accounts = db.query(AccountModel).all()
    if not accounts:
        return Response(status_code=204)
    return accounts


@app.get("/accounts/{account_id}", response_model=AccountWithOperations, tags=["👤 Contas"])
def get_account(account_id: int, db: Session = Depends(get_db)):
    account = db.query(AccountModel).filter(AccountModel.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    return account


# -------------------------
# Endpoints de operações
# -------------------------

@app.post("/accounts/{account_id}/operations", response_model=OperationSchema, status_code=201, tags=["💳 Operações"])
def add_operation(account_id: int, operation: OperationBase, db: Session = Depends(get_db)):
    account = db.query(AccountModel).filter(AccountModel.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")

    new_operation = OperationModel(
        description=operation.description,
        value=operation.value,
        account_id=account.id
    )
    db.add(new_operation)
    db.commit()
    db.refresh(new_operation)
    return new_operation


@app.get("/accounts/{account_id}/operations", response_model=list[OperationSchema], tags=["💳 Operações"])
def list_operations(account_id: int, db: Session = Depends(get_db)):
    account = db.query(AccountModel).filter(AccountModel.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")

    operations = db.query(OperationModel).filter(OperationModel.account_id == account.id).all()
    if not operations:
        return Response(status_code=204)
    return operations