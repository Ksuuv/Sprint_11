import allure
from methods import CreateAd


class TestCreateAd:

    @allure.title('Создание объявления')
    def test_create_ad(self, get_access_token):
        create_ad = CreateAd()
        token = get_access_token()

        response = create_ad.post_create_ad(token)
        assert response.status_code == 201 and response.json()['id'] is not None, (
            f'status_code = {response.status_code}, response = {response.json()}')