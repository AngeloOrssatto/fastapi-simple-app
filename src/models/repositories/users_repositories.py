from src.models.entities.users import Users
from src.models.settings.database_connection_handler import DBConnectionHandler
from src.models.repositories.interfaces.users_repositories import UsersRepositoryInterface
from sqlalchemy import insert, select

class UsersRepository(UsersRepositoryInterface):
    async def insert_users(self, user_infos: dict) -> None:
        async with DBConnectionHandler() as db:
            exec = insert(Users).values(**user_infos)
            await db.session.execute(exec)
            await db.session.commit()

    async def get_users_by_name(self, name: str) -> list[dict]:
        async with DBConnectionHandler() as db:
            query = select(Users).where(Users.c.username == name)
            result = await db.session.execute(query)
            rows = result.fetchall()

            users_list = [dict(row._mapping) for row in rows]
            return users_list