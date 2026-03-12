import pytest
from .user_finder import UserFinder

class UserRepositoryMock:
    def __init__(self):
        self.get_users_by_name_attributes = {}

    async def get_users_by_name(self, username: str) -> list[dict]:
        self.get_users_by_name_attributes['username'] = username
        return [{'username': 'ola'}, {'username': 'mundo'}]
    

@pytest.mark.asyncio
async def test_find_user_by_name():
    user_repository_mock = UserRepositoryMock()
    user_finder = UserFinder(user_repository_mock)

    username = 'test_user'
    response = await user_finder.find_user_by_name(username)

    assert user_repository_mock.get_users_by_name_attributes['username'] == username
    assert response == {
        'type': 'users',
        'count': 2,
        'attributes': [{'username': 'ola'}, {'username': 'mundo'}]
    }
    assert "attributes" in response
    assert isinstance(response["attributes"], list)
    assert all(isinstance(user, dict) for user in response["attributes"])