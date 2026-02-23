from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from sistema_investimentos import calcular_investimento

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Entrada(BaseModel):
    renda_mensal: float
    tolerancia_risco: float


@app.post("/calcular")
def calcular(dados: Entrada):

    resultado = calcular_investimento(
        dados.renda_mensal,
        dados.tolerancia_risco
    )

    return {
        "score": resultado
    }