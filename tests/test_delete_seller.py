import allure

from helpers import constants


@allure.story("Удаление продавца")
@allure.title("Проверка успешного удаления продавца")
@allure.tag("Positive")
def test_delete_user(api_client, create_seller):
    _, seller_id = create_seller
    resp = api_client.delete_seller(seller_id)
    with allure.step("Проверяем статус код"):
        with allure.step(f"Тело ответа : {resp.json()}"):
            assert resp.status_code == constants.SUCCESS


@allure.story("Удаление продавца")
@allure.title("Проверка удаления несуществующего продавца")
@allure.tag("Negative")
def test_delete_not_exist_seller(api_client):
    not_exist_id = 10 ** 9
    resp = api_client.delete_seller(not_exist_id)
    with allure.step("Проверяем статус код"):
        with allure.step(f"Тело ответа : {resp.json()}"):
            assert resp.status_code == constants.NOT_FOUND
