import pytest


@pytest.mark.asyncio
async def test_custom_exception_a(async_client):
    response = await async_client.get("/error/a")

    assert response.status_code == 418
    assert response.json()["error"] == "CUSTOM_A"


@pytest.mark.asyncio
async def test_custom_exception_b(async_client):
    response = await async_client.get("/error/b/999")

    assert response.status_code == 404
    assert response.json()["error"] == "CUSTOM_B"


@pytest.mark.asyncio
async def test_validation_error(async_client):
    payload = {
        "username": "vasya",
        "age": 17,
        "email": "invalid-email",
        "password": "123",
    }

    response = await async_client.post("/validate-user", json=payload)

    assert response.status_code == 422
    body = response.json()
    assert body["error"] == "VALIDATION_ERROR"
    assert isinstance(body["details"], list)
    assert len(body["details"]) > 0


@pytest.mark.asyncio
async def test_validation_success(async_client):
    payload = {
        "username": "valid_user",
        "age": 25,
        "email": "valid_user@example.com",
        "password": "secret123",
    }

    response = await async_client.post("/validate-user", json=payload)

    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "accepted"
    assert body["user"]["phone"] == "Unknown"

