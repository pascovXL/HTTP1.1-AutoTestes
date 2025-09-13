import json

import allure
import requests
from typing import Optional
from urllib.parse import urlparse, parse_qs


class UserClient:
    def __init__(self, base_url: str, session: requests.Session, headers: Optional[dict] = None):
        self.base_url = base_url.rstrip("/")
        self.session = session
        if headers:
            self.session.headers.update(headers)

    @allure.step("Создание продавца. Data = {user_data}")
    def create_seller(self, user_data: dict) -> requests.Response:
        url = f"{self.base_url}/create_seller"
        response = self.session.post(url, json=user_data)
        self._log_request_response(response, user_data)
        return response

    @allure.step("Получение данных о продавце. ID = {seller_id}")
    def get_seller(self, seller_id: int) -> requests.Response:
        url = f"{self.base_url}/get_seller?seller_id={seller_id}"
        response = self.session.get(url)
        self._log_request_response(response)
        return response

    @allure.step("Частичное изменение данных продавца. Data = {update_data}")
    def patch_seller(self, update_data: dict) -> requests.Response:
        url = f"{self.base_url}/block_seller"
        response = self.session.patch(url, json=update_data)
        self._log_request_response(response, update_data)
        return response

    @allure.step("Удаление продавца. ID = {seller_id}")
    def delete_seller(self, seller_id: int) -> requests.Response:
        url = f"{self.base_url}/delete/{seller_id}"
        response = self.session.delete(url)
        self._log_request_response(response)
        return response

    def _log_request_response(self, response, request_data=None):
        with allure.step("Детали запроса"):
            allure.attach(f"{response.request.method} {response.request.url}",
                          name="Полный запрос")
            parsed_url = urlparse(response.request.url)
            if parsed_url.query:
                query_parms = parse_qs(parsed_url.query)
                allure.attach(json.dumps(query_parms, indent=2),
                              name="Параметры запроса")
            if response.request.headers:
                allure.attach(json.dumps(dict(response.request.headers), indent=2),
                              name="Заголовки запроса")
            if request_data:
                allure.attach(json.dumps(request_data, indent=2, ensure_ascii=False),
                              name="Тело запроса", attachment_type=allure.attachment_type.JSON)
        with allure.step("Детали Ответа"):
            allure.attach(f"Статус: {response.status_code}", name="Статус код")
            if response.headers:
                allure.attach(json.dumps(dict(response.headers), indent=2),
                              name="Заголовки ответа")
                try:
                    if response.content:
                        response_json = response.json()
                        allure.attach(json.dumps(response_json, indent=2, ensure_ascii=False),
                                      name="Тело ответа", attachment_type=allure.attachment_type.JSON)
                    else:
                        allure.attach("Пустой ответ", name="Тело ответа")
                except ValueError:
                    allure.attach(response.text, name="Текст ответа")
                if hasattr(response, 'elapsed'):
                    allure.attach(f"Время ответа: {response.elapsed.total_seconds():.3f}s",
                                  name="Время выполнения")
