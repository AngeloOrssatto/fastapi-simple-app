import pytest
from .user_register import UserRegister
from src.errors.types.http_bad_request_error import HttpBadRequestError

class UserRepositoryMock:
    def __init__(self):
        self.insert_users_attributes = {}

    async def insert_users(self, user_data: dict) -> None:
        self.insert_users_attributes["user_data"] = user_data


@pytest.mark.asyncio
async def test_register_user():
    user_repository_mock = UserRepositoryMock()
    user_register = UserRegister(user_repository_mock)

    user_data = {
        'username': 'test_user',
        'age': 30,
        'uf': 'AC'
    }

    response = await user_register.register_user(user_data)

    assert user_repository_mock.insert_users_attributes["user_data"] == user_data
    assert response == {
        'type': 'user',
        'count': 1,
        'attributes': user_data
    }

@pytest.mark.asyncio
async def test_register_user_error_uf():
    user_repository_mock = UserRepositoryMock()
    user_register = UserRegister(user_repository_mock)

    invalid_uf_user_data = {
        'username': 'test_user',
        'age': 30,
        'uf': 'AB'  # Invalid UF
    }

    with pytest.raises(HttpBadRequestError) as excinfo:
        await user_register.register_user(invalid_uf_user_data)

    assert str(excinfo.value) == 'Invalid UF. UF must be located in Brazil.'
    assert not user_repository_mock.insert_users_attributes

@pytest.mark.asyncio
async def test_register_user_error_age():
    user_repository_mock = UserRepositoryMock()
    user_register = UserRegister(user_repository_mock)

    invalid_age_user_data = {
        'username': 'test_user',
        'age': -1,
        'uf': 'SP'
    }

    with pytest.raises(HttpBadRequestError) as excinfo:
        await user_register.register_user(invalid_age_user_data)
    
    assert str(excinfo.value) == 'Invalid age. Age must be between 0 and 120.'
    assert not user_repository_mock.insert_users_attributes