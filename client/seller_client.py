import allure
import requests
from typing import Optional


class UserClient:
    def __init__(self, base_url: str, session: requests.Session, headers: Optional[dict] = None):
        self.base_url = base_url.rstrip("/")
        self.session = session
        if headers:
            self.session.headers.update(headers)

    @allure.step("Создание продавца: data = {user_data}")
    def create_seller(self, user_data: dict) -> requests.Response:
        url = f"{self.base_url}/create_seller"
        return self.session.post(url, json=user_data)

    @allure.step("Получение данных о продавца: seller id = {seller_id}")
    def get_seller(self, seller_id: int) -> requests.Response:
        url = f"{self.base_url}/get_seller?seller_id={seller_id}"
        return self.session.get(url)

    @allure.step("Частичное изменение данных продавца")
    def patch_seller(self, update_data: dict) -> requests.Response:
        url = f"{self.base_url}/block_seller"
        return self.session.patch(url, json=update_data)

    @allure.step("Удаление продавца: seller id = {seller_id}")
    def delete_seller(self, seller_id: int) -> requests.Response:
        url = f"{self.base_url}/delete/{seller_id}"
        return self.session.delete(url)
