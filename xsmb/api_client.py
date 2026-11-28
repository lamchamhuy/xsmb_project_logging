"""Gọi API xosoapi.online: lấy 1 trang hoặc nhiều trang."""

import logging

import requests

from .config import API_URL, API_KEY

logger = logging.getLogger(__name__)

def test_api_connection(api_key: str) -> None:
    headers = {
        "X-API-Key": api_key.strip(),
        "Accept": "application/json",
        "User-Agent": "xsmb-project-logging/1.0",
    }

    response = requests.get(
        API_URL,
        headers=headers,
        params={"page": 1, "limit": 10},
        timeout=15,
    )

    print("Status code:", response.status_code)
    print("Content-Type:", response.headers.get("Content-Type"))
    print("Cloudflare Ray ID:", response.headers.get("CF-Ray"))
    print("Response body:", response.text[:500])

def fetch_page(page: int, limit: int, api_key: str) -> dict:
    """Gọi 1 trang, trả về response gốc dạng {"success", "data", "meta"}."""
    headers = {"X-API-Key": api_key, "Accept": "application/json"}
    params = {"page": page, "limit": limit}

    response = requests.get(API_URL, headers=headers, params=params)
    response.raise_for_status()
    return response.json()


def fetch_all_pages(pages: int, limit: int, api_key: str) -> list[dict]:
    """Lặp qua nhiều trang, gộp trường "data" của từng trang thành 1 list phẳng.

    Nếu 1 trang bị lỗi HTTP (kể cả rate limit 429), bỏ qua trang đó và chạy tiếp.
    """
    all_draws: list[dict] = []

    for page in range(1, pages + 1):
        try:
            payload = fetch_page(page, limit, api_key)
            all_draws.extend(payload["data"])
            logger.info("Đã lấy trang %d/%d (%d bản ghi)", page, pages, len(payload["data"]))
        except requests.exceptions.HTTPError as http_err:
            logger.warning("Bỏ qua trang %d do lỗi HTTP: %s", page, http_err)

    return all_draws

if __name__ == "__main__":
    print(1)
    # test_api_connection(API_KEY)
    new_data = fetch_all_pages(5, 10, API_KEY)
    print(new_data)
