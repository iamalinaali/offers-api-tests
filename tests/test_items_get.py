import pytest
from http_utils import create_client


# TESTCASES.md ID: 14 Summary: Получение объявления по валидному идентификатору
@pytest.mark.asyncio
async def test_get_offer_ok():
    # GIVEN
    existing_offer_id = "ae181b7e-999c-41ae-9e2b-c0b933680d0f"
    expected_offer = {
        "createdAt": "2025-12-28 19:51:28.91844 +0300 +0300",
        "id": "ae181b7e-999c-41ae-9e2b-c0b933680d0f",
        "name": "Тестовое объявление",
        "price": 1000,
        "sellerId": 130600,
        "statistics": {"contacts": 5, "likes": 10, "viewCount": 100},
    }

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/item/{existing_offer_id}")

    # THEN
    assert response.status_code == 200

    offers = response.json()
    assert offers is not None and len(offers) == 1
    assert offers[0] == expected_offer


# TESTCASES.md ID: 15 Summary: Получение объявления по несуществующему идентификатору UUID формата
@pytest.mark.asyncio
async def test_get_offer_by_nonexistent_uuid():
    # GIVEN
    nonexistent_id = "11111111-2222-3333-4444-555555555555"

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/item/{nonexistent_id}")

    # THEN
    assert response.status_code == 404


# TESTCASES.md ID: 16 Summary: Получение объявления по несуществующему идентификатору не UUID формата
@pytest.mark.asyncio
async def test_get_offer_by_invalid_uuid():
    # GIVEN
    invalid_id = "i-am-not-a-uuid"

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/item/{invalid_id}")

    # THEN
    assert response.status_code == 400
