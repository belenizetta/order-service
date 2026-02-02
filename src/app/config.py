from typing import Optional

class OrderService:
    def __init__(self, user_service_base_url: str, http_timeout_seconds: float, http_max_retries: int):
        self.user_service_base_url = user_service_base_url
        self.http_timeout_seconds = http_timeout_seconds
        self.http_max_retries = http_max_retries

    def get_user(self, user_id: str) -> Optional[str]:
        # Simulate fetching user from user service
        return f"User {user_id}"

class OrderValidator:
    def validate_stock(self, product_id: str, quantity: int) -> bool:
        # Simulate stock validation
        return True

class OrderController:
    def __init__(self, order_service: OrderService, order_validator: OrderValidator):
        self.order_service = order_service
        self.order_validator = order_validator

    def create_order(self, product_id: str, quantity: int) -> str:
        user = self.order_service.get_user("123")
        if user is None:
            return "User not found"

        if not self.order_validator.validate_stock(product_id, quantity):
            return "Insufficient stock"

        # Simulate creating order
        return f"Order created for {user} with product {product_id} and quantity {quantity}"

# Usage
if __name__ == "__main__":
    order_service = OrderService("http://user-service:8000", 5, 3)
    order_validator = OrderValidator()
    order_controller = OrderController(order_service, order_validator)

    print(order_controller.create_order("123", 10))