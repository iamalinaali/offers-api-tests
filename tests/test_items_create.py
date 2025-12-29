import pytest
from constants import SELLER_ID
from http_utils import create_client


# TESTCASES.md ID: 1 Summary: Создание объявления с валидными данными
@pytest.mark.asyncio
async def test_post_item_ok():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)

        # THEN
        assert response.status_code == 200

        response_json = response.json()
        status_message = response_json.get("status")

        assert status_message
        assert "Сохранили объявление" in status_message

        item_id = status_message.split(" - ")[1]
        assert item_id


# TESTCASES.md ID: 2 Summary: Создание объявления с идентичными данными уже существующего объявления этого же продавца
@pytest.mark.asyncio
async def test_post_duplicate_item_ok():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление 2",
        "price": 1001,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        first_item_response = await client.post("api/1/item", json=payload)

        # THEN
        assert first_item_response.status_code == 200

        first_item_status_message = first_item_response.json().get("status")

        assert first_item_status_message
        assert "Сохранили объявление" in first_item_status_message

        first_item_id = first_item_status_message.split(" - ")[1]
        assert first_item_id

        second_item_response = await client.post("api/1/item", json=payload)
        assert second_item_response.status_code == 200
        second_item_status_message = second_item_response.json().get("status")

        second_item_id = second_item_status_message.split(" - ")[1]
        assert second_item_id
        assert first_item_id != second_item_id


# TESTCASES.md ID: 3 Summary: Создание объявления с невалидным значением идентификатора продавца
@pytest.mark.asyncio
async def test_post_item_invalid_seller_id_string():
    # GIVEN
    payload = {
        "sellerID": "abcd",
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 3 Summary: Создание объявления с невалидным значением идентификатора продавца
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 1")
async def test_post_item_invalid_seller_id_negative():
    # GIVEN
    payload = {
        "sellerID": -1,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 4 Summary: Создание объявления без идентификатора продавца
@pytest.mark.asyncio
async def test_post_item_without_seller_id():
    # GIVEN
    payload = {
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 5 Summary: Создание объявления с невалидным значением цены
@pytest.mark.asyncio
async def test_post_item_invalid_price_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": "abcd",
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 5 Summary: Создание объявления с невалидным значением цены
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 2")
async def test_post_item_invalid_price_negative():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": -1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 6 Summary: Создание объявления без цены
@pytest.mark.asyncio
async def test_post_item_without_price():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением контактов
@pytest.mark.asyncio
async def test_post_item_invalid_contacts_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": "abcd"},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением контактов
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 4")
async def test_post_item_invalid_contacts_negative():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": -5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением добавлений в избранное
@pytest.mark.asyncio
async def test_post_item_invalid_likes_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": "abcd", "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением добавлений в избранное
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 4")
async def test_post_item_invalid_likes_negative():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": -10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением количества просмотров
@pytest.mark.asyncio
async def test_post_item_invalid_viewCount_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": "abcd", "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 7 Summary: Создание объявления с невалидным значением количества просмотров
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 4")
async def test_post_item_invalid_viewCount_negative():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": -100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 8 Summary: Создание объявления без контактов
@pytest.mark.asyncio
async def test_post_item_without_contacts():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 8 Summary: Создание объявления без добавлений в избранное
@pytest.mark.asyncio
async def test_post_item_without_likes():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 8 Summary: Создание объявления без количества просмотров
@pytest.mark.asyncio
async def test_post_item_without_viewCount():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "Тестовое объявление",
        "price": 1000,
        "statistics": {"likes": 10, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 9 Summary: Создание объявления без статистики
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 5")
async def test_post_item_without_statistics():
    # GIVEN
    payload = {"sellerID": SELLER_ID, "name": "Тестовое объявление", "price": 1000}

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400

        response_json = response.json()
        response_message = response_json.get("result").get("message")

        assert response_message
        assert "поле statistics обязательно" in response_message


# TESTCASES.md ID: 10 Summary: Создание объявления с невалидным значением названия
@pytest.mark.asyncio
async def test_post_item_invalid_name_empty_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": "",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 10 Summary: Создание объявления с невалидным значением названия
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 3")
async def test_post_item_invalid_name_whitespace_string():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": " ",
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 10 Summary: Создание объявления с невалидным значением названия
@pytest.mark.asyncio
async def test_post_item_invalid_name_number():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "name": 56,
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 11 Summary: Создание объявления без параметра названия
@pytest.mark.asyncio
async def test_post_item_without_name():
    # GIVEN
    payload = {
        "sellerID": SELLER_ID,
        "price": 1000,
        "statistics": {"likes": 10, "viewCount": 100, "contacts": 5},
    }

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 12 Summary: Создание объявления без тела запроса
@pytest.mark.asyncio
async def test_post_item_no_body():
    # GIVEN
    payload = None

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400


# TESTCASES.md ID: 13 Summary: Создание объявления с пустым объектом в теле запроса
@pytest.mark.asyncio
@pytest.mark.skip(reason="Ожидается багфикс BUGS.md ID: 6")
async def test_post_item_empty_json_in_body():
    # GIVEN
    payload = {}

    async with create_client() as client:
        # WHEN
        response = await client.post("api/1/item", json=payload)
        # THEN
        assert response.status_code == 400

        response_json = response.json()
        response_message = response_json.get("result").get("message")

        assert response_message
        assert "отсутствуют обязательные поля" in response_message
