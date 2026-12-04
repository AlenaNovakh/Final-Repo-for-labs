from abc import ABC, abstractmethod

# 1.ПРОКСИ
class Database(ABC):
    @abstractmethod
    def query(self, sql):
        pass

class RealDatabase(Database):
    def query(self, sql):
        print("Выполнение запроса:", sql)

class DatabaseProxy(Database):
    def __init__(self, has_access):
        self.has_access = has_access
        self.database = RealDatabase()
    def query(self, sql):
        if not self.has_access:
            print("Доступ запрещен. Запрос не выполнен.")
            return
        print("Доступ разрешен")
        self.database.query(sql)

# 2.АДАПТЕР
class ExternalPayment:
    def make_payment(self, amount):
        print(f"Внешний сервис: оплата {amount} руб. выполнена")

class Payment(ABC):
    @abstractmethod
    def pay(self, amount):
        pass

class PaymentAdapter(Payment):
    def __init__(self, external_payment):
        self.external_payment = external_payment
    def pay(self, amount):
        if amount <= 0:
            raise ValueError("Сумма оплаты должна быть положительной")
        self.external_payment.make_payment(amount)

# 3.МОСТ
class NotificationSender(ABC):
    @abstractmethod
    def send(self, message):
        pass

class EmailSender(NotificationSender):
    def send(self, message):
        print("Email:", message)

class SMSSender(NotificationSender):
    def send(self, message):
        print("SMS:", message)

class Notification(ABC):
    def __init__(self, sender):
        self.sender = sender

    @abstractmethod
    def notify(self, message):
        pass

class OrderNotification(Notification):
    def notify(self, message):
        self.sender.send("Уведомление о заказе: " + message)

class UrgentNotification(Notification):
    def notify(self, message):
        self.sender.send("СРОЧНО! " + message)

# ПРОВЕРКА РАБОТЫ

#ПРОКСИ
print("ПРОКСИ")

user_db = DatabaseProxy(False)
admin_db = DatabaseProxy(True)

user_db.query("SELECT * FROM users")
admin_db.query("SELECT * FROM users")

#АДАПТЕР
print("\nАДАПТЕР")

external_payment = ExternalPayment()
payment = PaymentAdapter(external_payment)
payment.pay(1500)

#МОСТ
print("\nМОСТ")

email_sender = EmailSender()
sms_sender = SMSSender()

notification1 = OrderNotification(email_sender)
notification1.notify("Ваш заказ оформлен")

notification2 = UrgentNotification(sms_sender)
notification2.notify("Ваш заказ отправлен")

notification3 = UrgentNotification(email_sender)
notification3.notify("Необходимо подтвердить заказ")