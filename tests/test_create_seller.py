import allure
import pytest

from helpers import constants
from helpers.utils import prepare_custom_user_data, remove_field_from_user_data


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с валидными данными")
@allure.tag("Positive")
def test_create_seller(api_client, user_data):
    resp = api_client.create_seller(user_data)

    with allure.step("Проверяем статус код"):
        with allure.step(f"Тело ответа : {resp.json()}"):
            assert resp.status_code == constants.SUCCESS


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным номером телефона")
@allure.tag("Negative")
@pytest.mark.parametrize("field, value", [
    ("phone", "+7943432116"),  # 11 цифр
    ("phone", "+794343211633"),  # 13 цифр
    ("phone", "79434321165")  # без +7
])
def test_create_seller_with_invalid_phone_data(api_client, user_data, field, value):
    with allure.step(f"Создание тела запроса с невалидным полем {field}: {value}"):
        test_data = prepare_custom_user_data(user_data, {field: value})
        resp = api_client.create_seller(test_data)

        with allure.step("Проверяем статус код"):
            with allure.step(f"Тело ответа : {resp.json()}"):
                assert resp.status_code == constants.BAD_REQUEST


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидной почтой")
@allure.tag("Negative")
@pytest.mark.parametrize("field, value", [
    ("email", "testemailgmail.com"),  # без @
    ("email", "testemail@gmailcom"),  # без .
    ("email", ""),  # пустая строка
    ("email", "testemail@gmail.c")  # после . 1 cимвол
])
def test_create_seller_with_invalid_email(api_client, user_data, field, value):
    with allure.step(f"Создание тела запроса с невалидным полем {field}: {value}"):
        test_data = prepare_custom_user_data(user_data, {field: value})
        resp = api_client.create_seller(test_data)

        with allure.step("Проверяем статус код"):
            with allure.step(f"Тело ответа : {resp.json()}"):
                assert resp.status_code == constants.BAD_REQUEST


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с невалидным инн")
@allure.tag("Negative")
@pytest.mark.parametrize("field, value", [
    ("inn", 131151132),
    ("inn", 13115113215)
])
def test_create_seller_with_invalid_inn(api_client, user_data, field, value):
    with allure.step(f"Создание тела запроса с невалидным полем {field}: {value}"):
        test_data = prepare_custom_user_data(user_data, {field: value})
        resp = api_client.create_seller(test_data)

        with allure.step("Проверяем статус код"):
            with allure.step(f"Тело ответа : {resp.json()}"):
                assert resp.status_code == constants.BAD_REQUEST


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с пустым полем")
@allure.tag("Negative")
@pytest.mark.parametrize("field", [
    'company_name',
    'phone',
    'email',
    'account_number',
    'inn',
    'bik'
])
def test_create_seller_with_no_field(api_client, user_data, field):
    with allure.step(f"Создание тела запроса без поля {field}"):
        test_data = remove_field_from_user_data(user_data, field)
        resp = api_client.create_seller(test_data)

        with allure.step("Проверяем статус код"):
            with allure.step(f"Тело ответа : {resp.json()}"):
                assert resp.status_code == constants.UNPROCESSABLE_ENTITY


@allure.feature("Создание продавца")
@allure.story("Проверка создания продавца с таким же инн как у другого продавца")
@allure.tag("Negative")
def test_create_seller_with_existing_inn(api_client, user_data):
    first_test_data = user_data
    existing_inn = first_test_data["inn"]
    with allure.step(f"Создание первого продавца с инн = {existing_inn}"):
        first_resp = api_client.create_seller(first_test_data)
        with allure.step(f"Тело ответа : {first_resp.json()}"):
            pass

    with allure.step("Проверка статус кода первого продавца"):
        assert first_resp.status_code == constants.SUCCESS

    with allure.step(f"Создание второго продавца с инн = {existing_inn}"):
        second_test_data = prepare_custom_user_data(user_data, {"inn": existing_inn})
        second_resp = api_client.create_seller(second_test_data)
        with allure.step(f"Тело ответа : {second_resp.json()}"):
            pass

    with allure.step("Проверка статус кода второго продавца"):
        assert second_resp.status_code == constants.CONFLICT
