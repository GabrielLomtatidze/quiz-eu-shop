
from abc import ABC, abstractmethod


class Notifier(ABC):
    """შეტყობინების გამომგზავნის საბაზო კლასი."""

    @abstractmethod
    def send(self, message):
        """შეტყობინების გაგზავნის აბსტრაქტული მეთოდი."""
        pass


class EmailNotifier(Notifier):
    """ელფოსტით შეტყობინების გაგზავნა."""

    def send(self, message):
        print(f"email: {message}")


class SMSNotifier(Notifier):
    """SMS შეტყობინების გაგზავნა."""

    def send(self, message):
        print(f"sms: {message}")


class OrderNotification:
    """შეკვეთის თანხის შეტყობინების გაგზავნა."""

    def __init__(self, notifier: Notifier):
        self.notifier = notifier

    def send_order_total(self, order):
        total = order.calculate_total()
        self.notifier.send(str(total))
