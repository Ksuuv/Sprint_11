import allure
from methods import UpdateAd, CreateAd
from data import ErrorsText


class TestUpdateAd:

    @allure.title('Редактирвоание объявления')
    def test_update_ad(self, get_access_token):
        create_ad = CreateAd()
        update_ad = UpdateAd()

        token = get_access_token()

        response = create_ad.post_create_ad(token)
        id_ad = response.json()['id']
        response = update_ad.patch_update_ad(token, id_ad)

        assert response.status_code == 200 and response.json()['price'] is not None, (
            f'status_code = {response.status_code}, response = {response.json()}')
        
    @allure.title('Редактирвоание объявления пользователем, который его не создавал')
    def test_update_ad_another_user(self, get_access_token):
        create_ad = CreateAd()
        update_ad = UpdateAd()
        errors_text = ErrorsText()

        token1 = get_access_token()
        token2 = get_access_token('1')
        response1 = create_ad.post_create_ad(token1)
        id_ad = response1.json().get('id')
        response2 = update_ad.patch_update_ad(token2, id_ad)

        assert response2.status_code == 401 and response2.json().get('message') == errors_text.offer_not_found, (
            f'status_code = {response2.status_code}, response = {response2.json()}')