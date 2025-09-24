import json
from channels.generic.websocket import AsyncWebsocketConsumer
from asgiref.sync import sync_to_async
from .models import Delivery

class DeliveryTrackingConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.delivery_id = self.scope['url_route']['kwargs']['delivery_id']
        self.room_group_name = f'tracking_{self.delivery_id}'

        await self.channel_layer.group_add(
            self.room_group_name,
            self.channel_name
        )
        await self.accept()

    async def disconnect(self, close_code):
        await self.channel_layer.group_discard(
            self.room_group_name,
            self.channel_name
        )

    async def receive(self, text_data):
        text_data_json = json.loads(text_data)
        geo = text_data_json['current_geo']
        delivery = await sync_to_async(Delivery.objects.get)(id=self.delivery_id)
        delivery.current_geo = geo
        await sync_to_async(delivery.save)()

        await self.channel_layer.group_send(
            self.room_group_name,
            {
                'type': 'location_update',
                'current_geo': geo
            }
        )

    async def location_update(self, event):
        await self.send(text_data=json.dumps({
            'current_geo': event['current_geo']
        }))