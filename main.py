from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class Pergunta(BaseModel):
    texto: str


@app.get("/")
def inicio():
    return {"Mensagem:": "Minha primeira API"}

@app.post("/perguntar")
def perguntar(pergunta: Pergunta):
    return {"resposta": f"Você perguntou: {pergunta.texto}"}
