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

@app.delete("/api/v1/users/delete/{user_id}")
async def delete_user(user_id: UUID):
    for user in db:
        if user.id == user_id:
            db.remove(user)
            return
    return {"message": "User not found"}

@app.put("/api/v1/users/update/{user_id}")
async def update_user(user_id: UUID, user: Usuario):
    for i, u in enumerate(db):
        if u.id == user_id:
            db[i] = user
            return {"message": "User updated successfully"}
    return {"message": "User not found"}

@app.get("/api/v1/users/search/")
async def search_users(primerNombre: Optional[str] = None, apellidos: Optional[str] = None):
    results = db
    if primerNombre:
        results = [user for user in results if user.primerNombre == primerNombre]
    if apellidos:
        results = [user for user in results if user.apellidos == apellidos]
    return results