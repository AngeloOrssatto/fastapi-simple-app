from fastapi import APIRouter
from fastapi.responses import JSONResponse

users_router = APIRouter(tags=["Users"])

@users_router.post("/users")
async def create_user():
    # Lógica para criar um usuário
    return JSONResponse(content={"message": "Usuário criado com sucesso!"}, status_code=200)
