from abc import ABC, abstractmethod

# 1.СТРАТЕГИЯ
class DeliveryStrategy(ABC):
    @abstractmethod
    def calculate(self):
        pass

class StandardDelivery(DeliveryStrategy):
    def calculate(self):
        return 300

class ExpressDelivery(DeliveryStrategy):
    def calculate(self):
        return 600

class FreeDelivery(DeliveryStrategy):
    def calculate(self):
        return 0

class OrderCalculator:
    def __init__(self, strategy):
        self.strategy = strategy

    def set_strategy(self, strategy):
        self.strategy = strategy

    def calculate_total(self, price):
        if price < 0:
            raise ValueError("Стоимость заказа не может быть отрицательной")
        return price + self.strategy.calculate()

# 2.ЦЕПОЧКА ОБЯЗАННОСТЕЙ
class Handler(ABC):
    def __init__(self):
        self.next_handler = None

    def set_next(self, handler):
        self.next_handler = handler
        return handler

    @abstractmethod
    def handle(self, order):
        pass

    def pass_to_next(self, order):
        if self.next_handler is not None:
            return self.next_handler.handle(order)
        return True

class ProductHandler(Handler):
    def handle(self, order):
        if not order.get("products"):
            print("Ошибка: заказ не содержит товаров")
            return False
        print("Проверка товаров пройдена")
        return self.pass_to_next(order)

class AddressHandler(Handler):
    def handle(self, order):
        if not order.get("address", "").strip():
            print("Ошибка: адрес доставки не указан")
            return False
        print("Проверка адреса пройдена")
        return self.pass_to_next(order)

class PaymentHandler(Handler):
    def handle(self, order):
        if not order.get("paid"):
            print("Ошибка: заказ не оплачен")
            return False
        print("Проверка оплаты пройдена")
        return self.pass_to_next(order)

# 3.ИТЕРАТОР
class OrderIterator:
    def __init__(self, orders):
        self.orders = orders
        self.position = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.position >= len(self.orders):
            raise StopIteration
        order = self.orders[self.position]
        self.position += 1
        return order

class OrderCollection:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        self.orders.append(order)

    def __iter__(self):
        return OrderIterator(self.orders)

#ПРОВЕРКА РАБОТЫ

#СТРАТЕГИЯ
print("СТРАТЕГИЯ")

calculator = OrderCalculator(StandardDelivery())
price = 2000

print("Обычная доставка:", calculator.calculate_total(price))

calculator.set_strategy(ExpressDelivery())
print("Экспресс-доставка:", calculator.calculate_total(price))

calculator.set_strategy(FreeDelivery())
print("Бесплатная доставка:", calculator.calculate_total(price))

#ЦЕПОЧКА ОБЯЗАННОСТЕЙ
print("\nЦЕПОЧКА ОБЯЗАННОСТЕЙ")

product_handler = ProductHandler()
address_handler = AddressHandler()
payment_handler = PaymentHandler()

product_handler.set_next(address_handler)
address_handler.set_next(payment_handler)

order = {
    "products": ["Ноутбук", "Мышь"],
    "address": "Москва, ул. Ленина, 10",
    "paid": True
}

if product_handler.handle(order):
    print("Заказ успешно проверен")

#ИТЕРАТОР
print("\nИТЕРАТОР")

orders = OrderCollection()

orders.add_order("Заказ №67")
orders.add_order("Заказ №52")
orders.add_order("Заказ №69")

for order in orders:
    print(order)