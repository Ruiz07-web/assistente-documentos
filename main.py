from fastapi import FastAPI, UploadFile
from pydantic import BaseModel
import requests
from pypdf import PdfReader
import io

app = FastAPI()

documento = {"texto": ""}

class Pergunta(BaseModel):
    texto: str

@app.get("/")
def inicio():
    return {"mensagem": "Minha primeira API"}

@app.post("/carregar-pdf")
async def carregar_pdf(arquivo: UploadFile):
    conteudo = await arquivo.read()
    leitor = PdfReader(io.BytesIO(conteudo))
    texto = ""
    for pagina in leitor.pages:
        texto += pagina.extract_text() or ""
    documento["texto"] = texto
    return {"mensagem": f"PDF carregado: {len(leitor.pages)} paginas, {len(texto)} caracteres."}

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    contexto = documento["texto"][:4000]
    if contexto:
        prompt = (
            "Use o texto abaixo para responder a pergunta. "
            "Se a resposta nao estiver no texto, diga que nao encontrou.\n\n"
            f"TEXTO:\n{contexto}\n\nPERGUNTA: {pergunta.texto}"
        )
    else:
        prompt = pergunta.texto
    resposta = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": "llama3.2:1b", "prompt": prompt, "stream": False},
        timeout=180,
    )
    return {"resposta": resposta.json()["response"]}