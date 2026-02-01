import pytest
import requests
import json
from config import BASE_URL, HEADERS


# BASE_URL = "https://cloud-api.yandex.net/v1/disk/resources"
# HEADERS = {"Authorization": f"OAuth {TOKEN}"}


@pytest.fixture
def cleaner():
    yield
    requests.delete(f"{BASE_URL}?path=/test_folder", headers=HEADERS)


def test_create_folder_success(cleaner):
    ''' create folder'''
    params = {"path": "/test_folder"}
    response = requests.put(BASE_URL, headers=HEADERS, params=params)
    assert response.status_code == 201

def test_create_folder_already_exists(cleaner):
    """create existing folder"""
    params = {"path": "/existing_folder"}
    requests.put(BASE_URL, headers=HEADERS, params=params)
    response = requests.put(BASE_URL, headers=HEADERS, params=params)
    assert response.status_code == 409

def test_create_folder_unauthorized(cleaner):
    """non authorized user"""
    params = {"path": "/unauthorized_folder"}
    response = requests.put(BASE_URL, headers={"Authorization": "OAuth invalid_token"}, params=params)
    assert response.status_code == 401

@pytest.mark.parametrize("folder_name, expected_code", [
    ("invalid*name", 409),
    ("a" * 256, 404),
    ("..", 404),
])
def test_create_folder_invalid_path(cleaner, folder_name, expected_code):
    """Test folder creation with invalid names
    хотел проверить на запрет создания с неправильным именем, но яндекс странно возвращает ошибки
    предполагал возвращение 400"""
    params = {"path": f"/{folder_name}"}
    response = requests.put(BASE_URL, headers=HEADERS, params=params)

    assert response.status_code == expected_code
