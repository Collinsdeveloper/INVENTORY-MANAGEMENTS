from services.openfoodfacts import get_product


def test_product_lookup():

    product = get_product("737628064502")

    assert product is not None