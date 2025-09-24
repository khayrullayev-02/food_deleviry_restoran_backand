from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from api.models import ChatMessage
from .serializers import ChatMessageSerializer  # Create similar to others

class ChatHistoryView(generics.ListAPIView):
    serializer_class = ChatMessageSerializer

    def get_queryset(self):
        return ChatMessage.objects.filter(order_id=self.kwargs['id'])