class InventoryItem:
    def __init__(self, warehouse_id: str, quantity: int, expiration_date: str):
        self.warehouse_id = warehouse_id
        self.quantity = quantity
        self.expiration_date = expiration_date

class Inventory:
    def __init__(self, product_id: str, warehouses: list[InventoryItem]):
        self.product_id = product_id
        self.warehouses = warehouses
