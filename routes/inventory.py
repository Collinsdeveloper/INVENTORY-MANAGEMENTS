from flask import Blueprint, jsonify, request
from database import db
from models import Inventory

inventory_bp = Blueprint("inventory", __name__)

# GET all inventory items
@inventory_bp.route("/inventory", methods=["GET"])
def get_inventory():
    items = Inventory.query.all()
    return jsonify([item.to_dict() for item in items]), 200


# GET one inventory item
@inventory_bp.route("/inventory/<int:item_id>", methods=["GET"])
def get_item(item_id):
    item = Inventory.query.get(item_id)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    return jsonify(item.to_dict()), 200


# POST new inventory item
@inventory_bp.route("/inventory", methods=["POST"])
def add_item():
    data = request.get_json()

    new_item = Inventory(
        name=data["name"],
        barcode=data["barcode"],
        quantity=data["quantity"],
        price=data["price"],
        category=data["category"]
    )

    db.session.add(new_item)
    db.session.commit()

    return jsonify(new_item.to_dict()), 201


# PATCH inventory item
@inventory_bp.route("/inventory/<int:item_id>", methods=["PATCH"])
def update_item(item_id):
    item = Inventory.query.get(item_id)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    data = request.get_json()

    item.name = data.get("name", item.name)
    item.barcode = data.get("barcode", item.barcode)
    item.quantity = data.get("quantity", item.quantity)
    item.price = data.get("price", item.price)
    item.category = data.get("category", item.category)

    db.session.commit()

    return jsonify(item.to_dict()), 200


# DELETE inventory item
@inventory_bp.route("/inventory/<int:item_id>", methods=["DELETE"])
def delete_item(item_id):
    item = Inventory.query.get(item_id)

    if not item:
        return jsonify({"error": "Item not found"}), 404

    db.session.delete(item)
    db.session.commit()

    return jsonify({"message": "Item deleted successfully"}), 200