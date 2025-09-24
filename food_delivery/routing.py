from django.urls import re_path
from chat.consumers import ChatConsumer
from orders.consumers import DeliveryTrackingConsumer  # We'll define this later

websocket_urlpatterns = [
    re_path(r'ws/chat/(?P<order_id>\d+)/$', ChatConsumer.as_asgi()),
    re_path(r'ws/tracking/(?P<delivery_id>\d+)/$', DeliveryTrackingConsumer.as_asgi()),
]