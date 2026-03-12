from fastapi import APIRouter
from fastapi.responses import JSONResponse
from src.main.composer.user_finder_composer import user_finder_composer
from src.views.http_types.http_request import HttpRequest

users_router = APIRouter(tags=["Users"])

@users_router.post("/users")
async def create_user():
    # Lógica para criar um usuário
    return JSONResponse(content={"message": "Usuário criado com sucesso!"}, status_code=200)

@users_router.get("/users/{username}")
async def get_users_by_name(username: str):
    request = HttpRequest(path_params={"username": username})
    user_finder = user_finder_composer()

    response = await user_finder.handle_find_user_by_name(request)

    return JSONResponse(content=response.body, status_code=response.status_code)