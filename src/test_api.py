import pytest

from utils.api_client import ApiClient

BASE_URL = "https://petstore.swagger.io/v2"

pet_id = 66
pet_name = "Candy"
pet_name_2 = "Bobik"
status_code_200 = 200
status_code_404 = 404


@pytest.fixture
def api_client():
    return ApiClient(BASE_URL)

def test_create_pet(api_client):
# 123565
   # Тело запроса
    data = {
        "id": pet_id,
        "name": pet_name,
        "photoUrls": ["http://example.com/photo.jpg"],
        "status": "available"
    }

    response = api_client.post("/pet", data=data)

    # Проверка ответа
    assert response.status_code == status_code_200
    assert response.json()["name"] == pet_name

def test_get_pet(api_client):
    response = api_client.get(f"/pet/{pet_id}")
    assert response.status_code == status_code_200
    assert response.json()["id"] == pet_id

def test_update_pet(api_client):
    data = {
        "id": pet_id,
        "name": pet_name_2,
        "photoUrls": ["http://example.com/photo.jpg"],
        "status": "available"
    }

    response = api_client.put("/pet", data=data)
    assert response.status_code == status_code_200
    assert response.json()["name"] == pet_name_2

def test_delete_pet(api_client):
    response = api_client.delete(f"/pet/{pet_id}")
    assert response.status_code == status_code_200

def test_get_pet_negative(api_client):
    response = api_client.get(f"/pet/99999999")
    assert response.status_code == status_code_404