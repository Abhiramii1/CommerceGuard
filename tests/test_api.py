import json
from urllib.request import Request, urlopen

API_URL = "https://dummyjson.com/products/1"


def get_product():
    request = Request(
        API_URL,
        headers={"User-Agent": "Mozilla/5.0 CommerceGuard QA Test"}
    )

    with urlopen(request, timeout=15) as response:
        status = response.status
        data = json.loads(response.read().decode("utf-8"))

    return status, data


def test_api_status_code():
    status, data = get_product()
    assert status == 200


def test_product_id():
    status, data = get_product()
    assert data["id"] == 1


def test_product_title():
    status, data = get_product()
    assert isinstance(data["title"], str)
    assert len(data["title"]) > 0