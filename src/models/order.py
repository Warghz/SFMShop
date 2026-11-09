from models.exceptions import InvalidOrderError
from models.product import Product

class Order:
    def __init__(self, user, products: list[Product]):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")
        self.user = user
        self.products = products

    def add_product(self, product):
        if isinstance(product, Product):
            self.products.append(product)
