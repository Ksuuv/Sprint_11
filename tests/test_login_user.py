import allure
from methods import LoginUser


class TestLoginUser:

    @allure.title('Проверка авторизации пользователя')
    def test_login_user(self, create_user):
        login_user = LoginUser()

        response = login_user.post_login_user(create_user)
        assert response.status_code == 201 and response.json()['user'] is not None, (
            f'status_code = {response.status_code}, response = {response.json()}')