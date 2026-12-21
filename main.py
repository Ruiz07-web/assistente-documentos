from fastapi import FastAPI
from pydantic import BaseModel
import requests

app = FastAPI()

class Pergunta(BaseModel):
    texto: str


@app.get("/")
def inicio():
    return {"Mensagem:": "Minha primeira API"}

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    resposta = requests.post(
        "http://localhost:11434/api/generate",
        json={
            "model": "llama3.2:1b",
            "prompt": pergunta.texto,
            "stream": False,
        }, 
        timeout=120,

    )
    dados = resposta.json()
    return {"resposta": dados["response"]}
