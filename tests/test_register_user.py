import allure
from methods import RegisterUser
from data import ErrorsText


class TestRegisterUser:

    @allure.title('Регистрация пользователя')
    def test_register_user(self):
        register_user = RegisterUser()

        response = register_user.post_register_user()
        assert response.status_code == 201 and response.json()['user'] is not None, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Регистрация пользователя с уже существующим email')
    def test_register_user_exist_email(self):
        register_user = RegisterUser()
        errors_text = ErrorsText()

        response = register_user.post_register_user_exist_email()
        assert response.status_code == 400 and response.json().get('message') == errors_text.mail_already_use, (
            f'status_code = {response.status_code}, response = {response.json()}')