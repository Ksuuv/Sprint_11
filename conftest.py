import pytest
from methods import LoginUser, RegisterUser
import requests
import helpers


@pytest.fixture
def create_user():
    login_user = LoginUser()

    email = helpers.email
    password = helpers.password
    create = {'email': f'{email}@yandex.ru', 'password': password, "submitPassword": password}
    login_data = {'email': f'{email}@yandex.ru', 'password': password}

    requests.post(f'{login_user.base_url}{login_user.register_url}', data=create)

    return login_data

@pytest.fixture
def get_access_token():
    def create_login_user_return_access_token(suffix=''):
        create_user = RegisterUser()
        login_user = LoginUser()

        email = helpers.email
        password = helpers.password
        create = {'email': f'{email}{suffix}@yandex.ru', 'password': password, "submitPassword": password}
        login = {'email': f'{email}{suffix}@yandex.ru', 'password': password}

        requests.post(f'{create_user.base_url}{create_user.register_url}', data=create)
        response = requests.post(f'{login_user.base_url}{login_user.login_url}', data=login)
        response_data = response.json()
        bearer_token = response_data['token']['access_token']

        return f"Bearer {bearer_token}"
    return create_login_user_return_access_token