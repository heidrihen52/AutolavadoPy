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

@app.delete("/api/v1/users/delete/{position}")
async def delete_user(position: int):
    if 0 <= position < len(db):
        db.pop(position)
        return {"message": f"User at position {position} deleted successfully"}
    return {"message": "Invalid position"}

@app.put("/api/v1/users/update/{position}")
async def update_user(position: int, user: Usuario):
    if 0 <= position < len(db):
        db[position] = user
        return {"message": f"User at position {position} updated successfully"}
    return {"message": "Invalid position"}

@app.get("/api/v1/users/search/")
async def search_users(primerNombre: Optional[str] = None, apellidos: Optional[str] = None):
    results = []
    for i, user in enumerate(db):
        match = True
        if primerNombre and user.primerNombre.lower() != primerNombre.lower():
            match = False
        if apellidos and user.apellidos.lower() != apellidos.lower():
            match = False
        if match:
            results.append({"position": i, "user": user})
    return results