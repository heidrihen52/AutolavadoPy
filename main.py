from fastapi import FastAPI
from typing import Optional, List
from uuid import UUID, uuid4
from model import Usuario, Genero, Role

app = FastAPI()

db: List[Usuario] = [
    Usuario(
        id=uuid4(),
        primerNombre="Raul",
        apellidos="Rufino Pazos",
        genero=Genero.masculino,
        roles=[Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Ana",
        apellidos="García López",
        genero=Genero.femenino,
        roles=[Role.admin, Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Luis",
        apellidos="Martínez Sánchez",
        genero=Genero.masculino,
        roles=[Role.user]
    ),
    Usuario(
        id=uuid4(),
        primerNombre="Marta",
        apellidos="Fernández Gómez",
        genero=Genero.otro,
        roles=[Role.admin]
    )

]

@app.get("/")
async def root():
    return {"message": "Hello World"}

@app.get("/api/v1/users")
async def get_users():
    return db