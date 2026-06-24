from fastapi import FastAPI
from pydantic import BaseModel
from typing import Optional


app = FastAPI()
class libro(BaseModel):
    titulo: str
    autor: str
    pagina: str
    editorial:Optional[str]



#"/127.0.0.1:8000#
@app.get("/")
def index():
    return {
        "nombre":"chikorita",
        "nombre2":"chikorita2"
    }
@app.get("/libros/{id}")
def mostrar_libro(id: int):
    return {
        "data":id 
    }
@app.post("/libros")
def insertar_libro(libro:libro):
    return {"message": f"libro {libro.titulo}insertado"}