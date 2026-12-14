
from order import Order
from notifier import (
    EmailNotifier,
    SMSNotifier,
    OrderNotification,
)


order = Order()

order.add_item("Laptop", 80, 1)
order.add_item("Mouse", 30, 1)

email_notification = OrderNotification(EmailNotifier())
email_notification.send_order_total(order)

sms_notification = OrderNotification(SMSNotifier())
sms_notification.send_order_total(order)

