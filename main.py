from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()


class Numeros(BaseModel):
    numero1: int
    numero2: int


@app.get("/teste")
def hello_world():
    return {"mensagem": "Hello World"}


# Soma - Formato 1
# http://localhost:8000/soma/4/3
@app.post("/soma/{numero1}/{numero2}")
def soma(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Soma - Formato 2
# http://localhost:8000/soma_formato2?numero1=3&numero2=3
@app.post("/soma_formato2")
def soma_formato2(numero1: int, numero2: int):
    total = numero1 + numero2
    return {"resultado": total}


# Soma - Formato 3
@app.post("/soma_formato3")
def soma_formato3(numeros: Numeros):
    total = numeros.numero1 + numeros.numero2
    return {"resultado": total}

