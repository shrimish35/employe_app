from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class UPIPayment(PaymentMethod):
    def pay(self, amount):
        print(f"UPI payment successful: {amount}")


class CardPayment(PaymentMethod):
    def pay(self, amount):
        print(f"Card payment successful: {amount}")


class PayPalPayment(PaymentMethod):
    def pay(self, amount):
        print(f"PayPal payment successful: {amount}")


class InventoryService:
    def check_stock(self, product, quantity):
        return product["stock"] >= quantity

    def reduce_stock(self, product, quantity):
        product["stock"] -= quantity
        print("Inventory updated")


class NotificationService:
    def send_order_confirmation(self, customer):
        print(f"Order confirmation sent to {customer}")


class OrderRepository(ABC):
    @abstractmethod
    def save(self, order):
        pass


class MySQLOrderRepository(OrderRepository):
    def save(self, order):
        print("Order saved into MySQL")


class OrderService:
    def __init__(self, payment_method, inventory_service, notification_service, order_repository):
        self.payment_method = payment_method
        self.inventory_service = inventory_service
        self.notification_service = notification_service
        self.order_repository = order_repository

    def create_order(self, customer, product, quantity):
        if quantity <= 0:
            raise ValueError("Quantity must be greater than zero")
        if not self.inventory_service.check_stock(product, quantity):
            return "Insufficient stock"
        amount = product["price"] * quantity
        self.payment_method.pay(amount)
        self.inventory_service.reduce_stock(product, quantity)
        order = {"customer": customer, "product": product["name"], "quantity": quantity, "amount": amount}
        self.order_repository.save(order)
        self.notification_service.send_order_confirmation(customer)
        return "Order placed successfully"


if __name__ == "__main__":
    product = {"name": "Laptop", "price": 50000, "stock": 10}
    service = OrderService(UPIPayment(), InventoryService(), NotificationService(), MySQLOrderRepository())
    print(service.create_order("Irfan", product, 2))