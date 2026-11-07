# Проверка в REPL из корня SFMShop/ (в src/main.py это не пишем)
from models import Product
from models import InsufficientStockError, SFMShopException

product = Product("Ноутбук", 50000, 10)
try:
    product.sell(100)
except InsufficientStockError as e:
    print("Ошибка склада:", e)
except SFMShopException as e:
    print("Ошибка проекта:", e)