from flask import Blueprint, jsonify
import json
import os
from dtos.product_dtos import ProductDetailsResponseDTO, InventoryDetailDTO

main_bp = Blueprint('main', __name__)

@main_bp.route('/', methods=['GET'])
def health_check():
    return jsonify({'status': 'UP'}), 200