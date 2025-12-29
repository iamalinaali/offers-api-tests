import pytest
from constants import SELLER_ID
from http_utils import create_client


@pytest.mark.asyncio
async def test_create_and_get_item_e2e():
    # GIVEN
    async with create_client() as client:
        payload = {
            "sellerID": SELLER_ID,
            "name": "Тестовое объявление e2e",
            "price": 1000,
            "statistics": {
                "likes": 10,
                "viewCount": 100,
                "contacts": 5,
            },
        }

        # WHEN
        response = await client.post("api/1/item", json=payload)
        response_json = response.json()
        status_message = response_json["status"]

        # THEN
        assert response.status_code == 200
        assert status_message is not None
        assert "Сохранили объявление" in status_message

        item_id = status_message.split(" - ")[1]
        assert item_id

        get_item = await client.get(f"api/1/item/{item_id}")
        assert get_item.status_code == 200

        actual_items = get_item.json()
        assert actual_items is not None and len(actual_items) == 1

        actual_item = actual_items[0]
        assert payload["sellerID"] == actual_item["sellerId"]
        assert payload["name"] == actual_item["name"]
        assert payload["price"] == actual_item["price"]
