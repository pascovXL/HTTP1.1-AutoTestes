import allure
import pytest

from tests.constants import SUCCESS, NOT_FOUND


@allure.story("Удаление продавца")
@allure.title("Проверка успешного удаления продавца")
@allure.tag("Positive")
def test_delete_user(api_client, create_seller):
    _, seller_id = create_seller
    resp = api_client.delete_seller(seller_id)
    with allure.step("Проверяем статус код"):
        assert resp.status_code == SUCCESS


@allure.story("Удаление продавца")
@allure.title("Проверка удаления несуществующего продавца")
@allure.tag("Negative")
def test_delete_not_exist_seller(api_client):
    not_exist_id = 10 ** 9
    resp = api_client.delete_seller(not_exist_id)
    with allure.step("Провевряем статус код"):
        assert resp.status_code == NOT_FOUND
