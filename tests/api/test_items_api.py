import allure
import requests


@allure.epic("Items API")
@allure.feature("Health check")
def test_health_check(api_url):
    with allure.step("Send GET request to health endpoint"):
        response = requests.get(f"{api_url}/health", timeout=5)

    with allure.step("Verify API status"):
        assert response.status_code == 200
        assert response.json() == {"status": "ok"}


@allure.epic("Items API")
@allure.feature("Get items")
def test_get_items(api_url):
    response = requests.get(f"{api_url}/items", timeout=5)

    assert response.status_code == 200
    assert isinstance(response.json(), list)
    assert len(response.json()) == 2


def test_get_existing_item(api_url):
    response = requests.get(f"{api_url}/items/1", timeout=5)

    assert response.status_code == 200
    assert response.json()["name"] == "Notebook"
    assert response.json()["price"] == 1200


def test_get_missing_item(api_url):
    response = requests.get(f"{api_url}/items/999", timeout=5)

    assert response.status_code == 404
    assert response.json()["error"] == "Item not found"


def test_create_item(api_url):
    payload = {
        "name": "Keyboard",
        "price": 1500,
    }

    response = requests.post(
        f"{api_url}/items",
        json=payload,
        timeout=5,
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Keyboard"
    assert response.json()["price"] == 1500
    assert "id" in response.json()


def test_create_item_with_invalid_data(api_url):
    payload = {
        "name": "",
        "price": -10,
    }

    response = requests.post(
        f"{api_url}/items",
        json=payload,
        timeout=5,
    )

    assert response.status_code == 400
    assert "error" in response.json()