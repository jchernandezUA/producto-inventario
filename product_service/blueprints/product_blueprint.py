from flask import Blueprint, jsonify
import json
import os
from dtos.product_dtos import ProductDetailsResponseDTO, InventoryDetailDTO

product_bp = Blueprint('product_bp', __name__)

# Helper function to load data from JSON files
def load_data(filename):
    filepath = os.path.join(os.path.dirname(__file__), '..', 'data', filename)
    with open(filepath, 'r') as f:
        return json.load(f)

@product_bp.route('/product-details/<string:product_id>', methods=['GET'])
def get_product_details(product_id):
    # Load hardcoded data
    products = load_data('product_data.json')
    inventory = load_data('inventory_data.json')

    product_info = next((p for p in products if p['id'] == product_id), None)
    inventory_info = next((i for i in inventory if i['productId'] == product_id), None)

    if not product_info:
        return jsonify({'message': 'Product not found'}), 404

    inventory_details = []
    if inventory_info:
        for item in inventory_info['warehouses']:
            inventory_details.append(InventoryDetailDTO(
                warehouse_id=item['warehouseId'],
                quantity=item['quantity'],
                expiration_date=item['expirationDate']
            ))

    response_dto = ProductDetailsResponseDTO(
        product_id=product_info['id'],
        name=product_info['name'],
        description=product_info['description'],
        unit_price=product_info['unitPrice'],
        inventory=inventory_details
    )

    return jsonify(response_dto.to_dict())
