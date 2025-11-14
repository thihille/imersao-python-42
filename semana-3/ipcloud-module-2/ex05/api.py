from fastapi import FastAPI, HTTPException, status
from datetime import datetime
from pydantic import BaseModel
import sys


#  Modelo de entrada para POST /
class Item(BaseModel):
    nome: str | None = None
    descricao: str | None = None


#  Instância da aplicação FastAPI
app = FastAPI()


#  Rota GET /
@app.get("/", status_code=status.HTTP_200_OK)
async def root():
    return {"message": "Bem-vindo à minha API!"}


# Rota POST /
@app.post("/", status_code=status.HTTP_201_CREATED)
async def receber_dados(item: Item):
    if not item.nome:
        raise HTTPException(status_code=400, detail="Campo 'nome' é obrigatório")
    return {"mensagem": "Dados recebidos com sucesso", "dados": item.model_dump()}


# Rota GET /info
@app.get("/info", status_code=status.HTTP_200_OK)
async def info():
    return {"now": str(datetime.now()), "version": sys.version}
