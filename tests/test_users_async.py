import pytest


@pytest.mark.asyncio
async def test_create_user(async_client, faker):
    payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }

    response = await async_client.post("/users", json=payload)

    assert response.status_code == 201
    body = response.json()
    assert body["id"] == 1
    assert body["username"] == payload["username"]
    assert body["age"] == payload["age"]


@pytest.mark.asyncio
async def test_get_existing_user(async_client, faker):
    create_payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }
    create_response = await async_client.post("/users", json=create_payload)
    user_id = create_response.json()["id"]

    response = await async_client.get(f"/users/{user_id}")

    assert response.status_code == 200
    assert response.json()["id"] == user_id


@pytest.mark.asyncio
async def test_get_missing_user(async_client):
    response = await async_client.get("/users/999")

    assert response.status_code == 404
    assert response.json()["error"] == "HTTP_ERROR"
    assert response.json()["message"] == "User not found"


@pytest.mark.asyncio
async def test_delete_existing_user(async_client, faker):
    create_payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }
    create_response = await async_client.post("/users", json=create_payload)
    user_id = create_response.json()["id"]

    delete_response = await async_client.delete(f"/users/{user_id}")

    assert delete_response.status_code == 204


@pytest.mark.asyncio
async def test_delete_same_user_twice(async_client, faker):
    create_payload = {
        "username": faker.user_name(),
        "age": faker.random_int(min=18, max=80),
    }
    create_response = await async_client.post("/users", json=create_payload)
    user_id = create_response.json()["id"]

    first_delete = await async_client.delete(f"/users/{user_id}")
    second_delete = await async_client.delete(f"/users/{user_id}")

    assert first_delete.status_code == 204
    assert second_delete.status_code == 404
    assert second_delete.json()["message"] == "User not found"

