import allure
import pytest

from helpers.utils import prepare_custom_user_data
from helpers import constants


@allure.story("Блокировка продавца")
@allure.title("Проверка успешной блокировки продавца")
@allure.tag("Positive")
@pytest.mark.parametrize("value", [
    True,
    False
])
def test_change_block_seller(api_client, create_seller, value):
    _, seller_id = create_seller
    with allure.step("Создаем тело запроса для частичного обновления данных"):
        test_update_data = {
            "seller_id": seller_id,
            "is_blocked": value
        }
        resp_patch = api_client.patch_seller(test_update_data)
        resp_get = api_client.get_seller(seller_id)
        with allure.step("Проверяем статус код и изменение данных"):
            with allure.step(f"Тело ответа GET: {resp_get.json()}"):
                assert resp_patch.status_code == constants.NO_CONTENT
                assert resp_get.json().get("is_blocked") == value


@allure.story("Блокировка продавца")
@allure.title("Проверка что лишние данные о продавце не обновляются")
@allure.tag("Negative")
@pytest.mark.parametrize("field, value", [
    ("company_name", "company"),
    ("phone", "79545363"),
    ("email", "gfd@saf.fds"),
    ("account_number", "654636"),
    ("inn", "83975"),
    ("bik", "5423")
])
def test_change_other_field(api_client, create_seller, field, value):
    test_data, seller_id = create_seller
    account_number = test_data["account_number"]
    test_data = prepare_custom_user_data(test_data, {"account_number": str(account_number)})
    with allure.step("Создаем тело запроса для частичного обновления данных"):
        test_update_data = {
            "seller_id": seller_id,
            "is_blocked": False,
            field: value
        }
        resp_patch = api_client.patch_seller(test_update_data)
        resp_get = api_client.get_seller(seller_id)
        resp_json = resp_get.json()
        with allure.step("Проверяем статус код и изменение данных"):
            with allure.step(f"Тело ответа GET: {resp_get.json()}"):
                assert resp_patch.status_code == constants.NO_CONTENT
                assert resp_json[field] == test_data[field]
