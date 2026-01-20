import requests
import helpers
import urls
import allure
import data
from requests_toolbelt.multipart.encoder import MultipartEncoder


class Methods:
    def __init__(self):
        self.base_url = urls.base_url
        self.register_url = urls.register_url
        self.login_url = urls.login_url
        self.create_ad_url = urls.create_ad_url
        self.update_ad_url = urls.update_ad_url
        self.download_img_url = urls.download_img_url
        self.delete_ad_url = urls.delete_ad_url


class RegisterUser(Methods):
    
    @allure.step('Метод регистрации пользователя')
    def post_register_user(self):
        password = helpers.password
        payload = {"email": f'{helpers.email}@ya.ru', "password": password, "submitPassword": password}
        response = requests.post(f'{self.base_url}{self.register_url}', data=payload)
        return response
    
    @allure.step('Метод регистрации пользователя с уже существующим email')
    def post_register_user_exist_email(self):
        password = helpers.password
        payload = {"email": f'{helpers.email}@yandex.ru', "password": password, "submitPassword": password}
        requests.post(f'{self.base_url}{self.register_url}', data=payload)
        response = requests.post(f'{self.base_url}{self.register_url}', data=payload)
        return response
    
class LoginUser(Methods):

    @allure.step('Метод авторизации пользователя')
    def post_login_user(self, user):
        response = requests.post(f'{self.base_url}{self.login_url}', data=user)
        return response
    
class CreateAd(Methods):

    @allure.step('Метод создания объявления')
    def post_create_ad(self, token):
        multipart_data = MultipartEncoder(fields=data.ad_data)
        headers = {'Authorization': token, 'Content-Type': multipart_data.content_type}
        response = requests.post(f'{self.base_url}{self.create_ad_url}', data=multipart_data, headers=headers)
        return response
    
class UpdateAd(Methods):

    @allure.step('Метод редактирования объявления')
    def patch_update_ad(self, token, id_ad):
        multipart_data = MultipartEncoder(fields=data.ad_update_data)
        headers = {'Authorization': token, 'Content-Type': multipart_data.content_type}
        response = requests.patch(f'{self.base_url}{self.update_ad_url}{id_ad}', data=multipart_data, headers=headers)
        return response
    
class DeleteAd(Methods):

    @allure.step('Метод удаления объявления')
    def delete_delete_ad(self, token, id_ad):
        headers = {'Authorization': token}
        response = requests.delete(f'{self.base_url}{self.delete_ad_url}{id_ad}', headers=headers)
        return response