from src.models.repositories.interfaces.users_repositories import UsersRepositoryInterface
from src.controllers.interfaces.user_finder import UserFinderInterface

class UserFinder(UserFinderInterface):
    def __init__(self, users_repository: UsersRepositoryInterface) -> None:
        self.__users_repository = users_repository

    async def find_user_by_name(self, username: str) -> list[dict]:
        users = await self.__users_repository.get_users_by_name(username)
        return {
            'type': 'users',
            'count': len(users),
            'attributes': users
        }