from .exceptions import InsufficientStockError, ValidationError

class Product:
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"Товар: {self.name}, Цена: {self.price} руб., Количество: {self.quantity}"

    def __repr__(self):
        return f"Product({self.name}, {self.price}, {self.quantity})"

    def __lt__(self, other):
        return self.price < other.price

    def __eq__(self, other):
        return self.name == other.name and self.price == other.price

    @property
    def price(self):
        return self._price

    @price.setter
    def price(self, price):
        if price < 0:
            raise ValidationError("Цена не может быть отрицательной")
        
        self._price = price
    
    def sell(self, amount):
        if self.quantity < amount:
            raise InsufficientStockError(
                f"Товара недостаточно. На складе: {self.quantity}, требуется: {amount}"
            )
        self.quantity = self.quantity - amount

    def apply_discount(price, percent):
        return price * (1 - percent / 100)

