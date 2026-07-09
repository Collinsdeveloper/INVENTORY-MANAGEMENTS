import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"
HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
}


def get_product(barcode):
    try:
        response = requests.get(
            f"{BASE_URL}/{barcode}.json",
            headers=HEADERS,
            timeout=10,
        )
    except requests.RequestException:
        return None

    if response.status_code != 200:
        return None

    data = response.json()

    if data.get("status") == 0:
        return None

    return data.get("product")