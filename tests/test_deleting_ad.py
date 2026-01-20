import allure
from methods import CreateAd, DeleteAd
import data


class TestDeleteAd:

    @allure.title('Удаление объявления')
    def test_delete_ad(self, get_access_token):
        create_ad = CreateAd()
        delete_ad = DeleteAd()

        token = get_access_token()

        response = create_ad.post_create_ad(token)
        id_ad = response.json().get('id')
        response = delete_ad.delete_delete_ad(token, id_ad)

        assert response.status_code == 200 and response.json().get('message') == data.success_del_ad, (
            f'status_code = {response.status_code}, response = {response.json()}')
        