import secrets
import string

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI(title="Gerador de Senhas Seguras API")


class GerarSenhaRequest(BaseModel):
    tamanho: int = Field(ge=8, le=128)
    maiusculas: bool = True
    minusculas: bool = True
    numeros: bool = True
    simbolos: bool = True


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/gerar-senha")
def gerar_senha(req: GerarSenhaRequest):
    categorias = []
    if req.maiusculas:
        categorias.append(string.ascii_uppercase)
    if req.minusculas:
        categorias.append(string.ascii_lowercase)
    if req.numeros:
        categorias.append(string.digits)
    if req.simbolos:
        categorias.append(string.punctuation)

    if not categorias:
        raise HTTPException(status_code=400, detail="Escolha pelo menos uma categoria")

    caracteres = [secrets.choice(cat) for cat in categorias]

    todos = "".join(categorias)
    while len(caracteres) < req.tamanho:
        caracteres.append(secrets.choice(todos))

    secrets.SystemRandom().shuffle(caracteres)
    senha = "".join(caracteres)

    return {"senha": senha}
