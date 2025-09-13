import allure

from helpers import constants


@allure.feature("Получение продавца")
@allure.story("Проверка успешного получения продавца")
@allure.tag("Positive")
def test_get_seller(api_client, create_seller):
    expected_seller, seller_id = create_seller
    resp = api_client.get_seller(seller_id)
    with allure.step("Проверяем статус код и тело ответа"):
        with allure.step(f"Тело ответа : {resp.json()}"):
            assert resp.status_code == constants.SUCCESS
            resp_json = resp.json()
            assert resp_json["id"] == seller_id
            assert resp_json["company_name"] == expected_seller["company_name"]
            assert resp_json["phone"] == expected_seller["phone"]
            assert resp_json["email"] == expected_seller["email"]
            assert resp_json["account_number"] == str(expected_seller["account_number"])
            assert resp_json["inn"] == expected_seller["inn"]
            assert resp_json["bik"] == expected_seller["bik"]


@allure.feature("Получение продавца")
@allure.story("Проверка получения несуществующего продавца")
@allure.tag("Negative")
def test_get_not_exist_seller(api_client):
    no_exist_id = 10 ** 9
    resp = api_client.get_seller(no_exist_id)
    with allure.step("Проверяем статус код и тело ответа"):
        with allure.step(f"Тело ответа : {resp.json()}"):
            assert resp.status_code == constants.NOT_FOUND
            assert resp.json() == {"detail": "Seller not found"}
