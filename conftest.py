import requests
import faker
import pytest

from client.seller_client import UserClient
from config import SELLER_SERVICE_HOST


def pytest_addoption(parser):
    parser.addoption("--api_url", default=SELLER_SERVICE_HOST)


versions = {
    'versions': 'fb8fd2d4-7f86-4891-bdc2-bf70999ce9ec'
                '5b1bde6b-d9a2-4e74-80e4-bce55e92437b'
                '525f1656-f5b6-4fe5-9d11-e2ec43565c5c'
}


@pytest.fixture(scope="session")
def api_client(request):
    base_url = request.config.getoption("--api_url")
    session = requests.Session()
    yield UserClient(session=session, base_url=base_url, headers=versions)
    session.close()


@pytest.fixture()
def user_data():
    fake = faker.Faker()
    return {
        "company_name": fake.name(),
        "phone": fake.numerify(text=f'+7{10 * "#"}'),
        "email": fake.email(),
        "account_number": fake.random_int(min=10 ** 19, max=10 ** 20 - 1),
        "inn": fake.random_int(min=10 ** 9, max=10 ** 10 - 1),
        "bik": fake.random_int(min=10 ** 8, max=10 ** 9 - 1)
    }


@pytest.fixture
def create_seller(api_client, user_data):
    resp = api_client.create_seller(user_data)
    seller_id = resp.json().get("seller_id")
    if seller_id is None:
        raise ValueError(f"id = None. Response: {resp.json()}")

    return user_data, resp.json().get("seller_id")
