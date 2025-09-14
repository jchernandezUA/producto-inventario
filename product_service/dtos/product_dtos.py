from typing import List

class InventoryDetailDTO:
    def __init__(self, warehouse_id: str, quantity: int, expiration_date: str):
        self.warehouse_id = warehouse_id
        self.quantity = quantity
        self.expiration_date = expiration_date

    def to_dict(self):
        return {
            "warehouseId": self.warehouse_id,
            "quantity": self.quantity,
            "expirationDate": self.expiration_date
        }

class ProductDetailsResponseDTO:
    def __init__(self, product_id: str, name: str, description: str, unit_price: float, inventory: List[InventoryDetailDTO]):
        self.product_id = product_id
        self.name = name
        self.description = description
        self.unit_price = unit_price
        self.inventory = inventory

    def to_dict(self):
        return {
            "productId": self.product_id,
            "name": self.name,
            "description": self.description,
            "unitPrice": self.unit_price,
            "inventory": [item.to_dict() for item in self.inventory]
        }
