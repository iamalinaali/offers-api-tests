import pytest
from http_utils import create_client


# TESTCASES.md ID: 17 Summary: Получение всех объявлений продавца по его валидному идентификатору
@pytest.mark.asyncio
async def test_get_offer_ok():
    # GIVEN
    seller_id = 860706
    expected_offers = [
        {
            "createdAt": "2025-12-28 23:53:42.822025 +0300 +0300",
            "id": "5df9251b-5fac-4c3e-a31a-8312b10731fd",
            "name": "Объявление",
            "price": 1000,
            "sellerId": seller_id,
            "statistics": {"contacts": 5, "likes": 10, "viewCount": 100},
        },
        {
            "createdAt": "2025-12-28 23:53:47.156306 +0300 +0300",
            "id": "87c89756-2894-49e8-b94a-a2526469c252",
            "name": "Объявление 2",
            "price": 1000,
            "sellerId": seller_id,
            "statistics": {"contacts": 5, "likes": 10, "viewCount": 100},
        },
    ]

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/{seller_id}/item")

    # THEN
    assert response.status_code == 200

    offers = response.json()
    assert offers == expected_offers


# TESTCASES.md ID: 18 Summary: Получение всех объявлений продавца по несуществующему идентификатору продавца
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 7")
async def test_get_offer_by_nonexistent_seller_id():
    # GIVEN
    nonexistent_seller_id = 860700

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/{nonexistent_seller_id}/item")

    # THEN
    assert response.status_code == 404


# TESTCASES.md ID: 19 Summary: Получение всех объявлений продавца по невалидному идентификатору продавца
@pytest.mark.asyncio
async def test_get_offer_by_invalid_seller_id():
    # GIVEN
    invalid_seller_id = "abcd"

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/{invalid_seller_id}/item")

    # THEN
    assert response.status_code == 400
    response_json = response.json()
    response_message = response_json.get("result").get("message")

    assert response_message
    assert "передан некорректный идентификатор продавца" in response_message
