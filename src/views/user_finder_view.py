from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from src.controllers.interfaces.user_finder import UserFinderInterface
from src.errors.error_handler import error_handler

class UserFinderView:
    def __init__(self, controller: UserFinderInterface) -> None:
        self.__controller= controller

    async def handle_find_user_by_name(self, request: HttpRequest) -> HttpResponse:
        try:
            user_data = request.path_params["username"]
            response = await self.__controller.find_user_by_name(user_data)
            return HttpResponse(body=response, status_code=200)
        except Exception as e:
            error_handler(e)