import requests

BASE_URL = "https://world.openfoodfacts.org/api/v0/product"

def get_product(barcode):
    response = requests.get(f"{BASE_URL}/{barcode}.json")

    if response.status_code != 200:
        return None

    data = response.json()

    if data.get("status") == 0:
        return None

    return data["product"]