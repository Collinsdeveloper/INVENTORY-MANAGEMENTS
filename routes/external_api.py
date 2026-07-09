from flask import Blueprint, jsonify
from services.openfoodfacts import get_product

external_api_bp = Blueprint("external_api", __name__)

@external_api_bp.route("/product/<barcode>", methods=["GET"])
def search_product(barcode):

    product = get_product(barcode)

    if not product:
        return jsonify({"error": "Product not found"}), 404

    return jsonify(product), 200