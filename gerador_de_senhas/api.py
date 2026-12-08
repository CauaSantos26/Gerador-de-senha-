import secrets
import string

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel, Field

app = FastAPI(title="Gerador de Senhas Seguras API")


class GerarSenhaRequest(BaseModel):
    tamanho: int = Field(ge=8, le=128)
    maiusculas: bool = True
    minusculas: bool = True
    numeros: bool = True
    simbolos: bool = True


@app.get("/", response_class=HTMLResponse)
def pagina():
    return """
    <!DOCTYPE html>
    <html lang="pt-BR">
    <head>
      <meta charset="utf-8">
      <title>Gerador de Senhas Seguras</title>
    </head>
    <body>
      <h1>Gerador de Senhas Seguras</h1>

      <label>Tamanho da senha:
        <input type="number" id="tamanho" value="12" min="8" max="128">
      </label><br><br>

      <label><input type="checkbox" id="maiusculas" checked> Letras maiúsculas</label><br>
      <label><input type="checkbox" id="minusculas" checked> Letras minúsculas</label><br>
      <label><input type="checkbox" id="numeros" checked> Números</label><br>
      <label><input type="checkbox" id="simbolos" checked> Símbolos</label><br><br>

      <button onclick="gerar()">Gerar senha</button>

      <p id="resultado"></p>

      <script>
        async function gerar() {
          const res = await fetch("/gerar-senha", {
            method: "POST",
            headers: {"Content-Type": "application/json"},
            body: JSON.stringify({
              tamanho: Number(document.getElementById("tamanho").value),
              maiusculas: document.getElementById("maiusculas").checked,
              minusculas: document.getElementById("minusculas").checked,
              numeros: document.getElementById("numeros").checked,
              simbolos: document.getElementById("simbolos").checked
            })
          });
          const data = await res.json();
          document.getElementById("resultado").textContent =
            res.ok ? data.senha : (data.detail || "Erro ao gerar a senha");
        }
      </script>
    </body>
    </html>
    """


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
