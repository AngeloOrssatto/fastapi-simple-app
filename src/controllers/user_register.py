from src.models.repositories.interfaces.users_repositories import UsersRepositoryInterface
from src.controllers.interfaces.user_register import UserRegisterInterface
from src.errors.types.http_bad_request_error import HttpBadRequestError

LIST_UF = ['AC', 'AL', 'AP', 'AM', 'BA', 'CE', 'DF', 'ES', 'GO', 'MA', 'MT', 'MS', 'MG', 'PA', 'PB', 'PR', 'PE', 'PI', 'RJ', 'RN', 'RS', 'RO', 'RR', 'SC', 'SP', 'SE', 'TO']

class UserRegister(UserRegisterInterface):
    def __init__(self, users_repository: UsersRepositoryInterface) -> None:
        self.__users_repository = users_repository

    async def register_user(self, user_data: dict) -> dict:
        self.__validade_user_data(user_data)
        await self.__register_user(user_data)
        return self.__format_response(user_data)

    def __validade_user_data(self, user_data: dict) -> None:
        age = user_data['age']
        uf = user_data['uf']

        if age < 0 or age > 120:
            raise HttpBadRequestError('Invalid age. Age must be between 0 and 120.')
        
        if uf not in LIST_UF:
            raise HttpBadRequestError('Invalid UF. UF must be located in Brazil.')

    async def __register_user(self, user_data: dict) -> dict:
        await self.__users_repository.insert_users(user_data)

    def __format_response(self, user_data: dict) -> dict:
        return {
            'type': 'user',
            'count': 1,
            'attributes': user_data
        }