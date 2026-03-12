from .users_repositories import UsersRepository
import pytest

@pytest.mark.asyncio
@pytest.mark.skip(reason="Insert in DB, not necessary to run every time")
async def test_insert_users():
    user_infos = {
        "username": "John Doe",
        "age": 30,
        "uf": "SP"
    }
    users_repo = UsersRepository()
    await users_repo.insert_users(user_infos)
    
@pytest.mark.asyncio
@pytest.mark.skip(reason="Select in DB, not necessary to run every time")
async def test_get_users_by_name():
    users_repo = UsersRepository()
    users = await users_repo.get_users_by_name("John Doe")
    
    print(users)
    assert len(users) > 0
    assert users[0]["username"] == "John Doe"