from fastapi import FastAPI, HTTPException, Depends, Response
from sqlalchemy.orm import Session
from database import get_db
from schemas import AccountWithOperations
from models import Account as AccountModel
from schemas import AccountCreate, Account as AccountSchema

# api.py: Inicialização da aplicação, configuração das rotas e dependências

app = FastAPI(title="NingiPoints API")

@app.put("/accounts", response_model=AccountSchema, status_code=201)
def create_account(account: AccountCreate, db: Session = Depends(get_db)):
    """
    PUT: Cria uma nova conta em accounts
    RETORNO: 201 criado com sucesso
             409 caso o cadastro já tenha possua o mesmo e-mail
    """
    existing = (
        db.query(AccountModel).filter(AccountModel.email == account.email).first()
    )
    if existing:
        raise HTTPException(status_code=409, detail="Conta já existe com este e-mail")

    new_account = AccountModel(name=account.name, email=account.email)
    db.add(new_account)
    db.commit()
    db.refresh(new_account)
    
    return new_account

@app.get("/accounts", response_model=list[AccountSchema])
def list_accounts(db: Session = Depends(get_db)):
    """
    Lista as contas cadastradas no banco de dados.
    Retorna 200 se o get acontecer com sucesso, ou 204 caso não tenha contas cadastradas.
    """
    accounts = db.query(AccountModel).all()
    if not accounts:
        return Response(status_code=204)
    return accounts


@app.get("/accounts/{account_id}", response_model=AccountWithOperations)
def get_account(account_id: int, db: Session = Depends(get_db)):
    """
    Carrega uma conta existente através da url /accounts/account_id.
    Retorna 200 se o get ocorrer com sucesso, ou 404 se account_id não for encontrado.
    """
    account = db.query(AccountModel).filter(AccountModel.id == account_id).first()
    if not account:
        raise HTTPException(status_code=404, detail="Conta não encontrada")
    
    # Cria o Pydantic model explicitamente
    account_with_ops = AccountWithOperations(
        id=account.id,
        name=account.name,
        email=account.email,
        operations=[]  # lista vazia por enquanto
    )
    return account_with_ops
