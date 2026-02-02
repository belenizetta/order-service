from typing import Optional

class Order:
    def __init__(self, user_id: str, product_id: str, quantity: int):
        self.user_id = user_id
        self.product_id = product_id
        self.quantity = quantity

    def validate_stock(self, stock: Optional[int]) -> bool:
        if stock is None:
            return False
        return stock >= self.quantity

    def create_order(self, stock: Optional[int]) -> bool:
        if not self.validate_stock(stock):
            return False
        # Simulate creating order
        print(f"Order created for user {self.user_id} with product {self.product_id} and quantity {self.quantity}")
        return True