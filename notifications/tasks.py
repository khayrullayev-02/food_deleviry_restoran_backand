from celery import shared_task
from fcm_django.models import FCMDevice
from api.models import Order

@shared_task
def send_order_notification(order_id):
    order = Order.objects.get(id=order_id)
    devices = FCMDevice.objects.filter(user=order.user)
    devices.send_message(title="Order Update", body=f"Your order is now {order.status}")
    # Add email logic if needed