import pytest
from http_utils import create_client


# TESTCASES.md ID: 20 Summary: Получение статистики объявления по валидному идентификатору
@pytest.mark.asyncio
async def test_get_statistics_ok():
    # GIVEN
    existing_offer_id = "ae181b7e-999c-41ae-9e2b-c0b933680d0f"
    expected_statistic = [{"contacts": 5, "likes": 10, "viewCount": 100}]

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/statistic/{existing_offer_id}")

    # THEN
    assert response.status_code == 200

    statistics = response.json()
    assert statistics is not None and len(statistics) == 1
    assert statistics == expected_statistic


# TESTCASES.md ID: 21 Summary: Получение статистики объявления по несуществующему идентификатору UUID формата
@pytest.mark.asyncio
async def test_get_statistics_not_found():
    # GIVEN
    nonexistent_id = "11111111-2222-3333-4444-555555555555"

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/statistic/{nonexistent_id}")

    # THEN
    assert response.status_code == 404


# TESTCASES.md ID: 22 Summary: Получение статистики объявления по несуществующему идентификатору не UUID формата
@pytest.mark.asyncio
async def test_get_statistics_string_id():
    # GIVEN
    invalid_id = "i-am-not-a-uuid"

    # WHEN
    async with create_client() as client:
        response = await client.get(f"api/1/statistic/{invalid_id}")

    # THEN
    assert response.status_code == 400
