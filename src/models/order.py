from models.exceptions import InvalidOrderError

class Order:
    def __init__(self, user, products):
        if not products:
            raise InvalidOrderError("Заказ невалиден: пустой список товаров")
        self.user = user
        self.products = products