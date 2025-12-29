import httpx
from constants import HOST

headers = {"Content-Type": "application/json", "Accept": "application/json"}


def create_client():
    return httpx.AsyncClient(base_url=HOST, headers=headers)
