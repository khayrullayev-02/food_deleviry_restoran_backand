from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.core.exceptions import PermissionDenied
from .models import Order, Delivery, PromoCode
from .serializers import OrderSerializer, DeliverySerializer, PromoCodeSerializer
from .payment_handlers import handle_stripe_payment, handle_payme_payment
from notifications.tasks import send_order_notification
from api.permissions import IsOwnerOrAdmin
from django.utils import timezone

class OrderCreateView(generics.CreateAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        order = serializer.save(user=self.request.user, final_price=serializer.validated_data['total_price'])
        if order.payment_method == 'stripe':
            handle_stripe_payment(order)
        elif order.payment_method in ('payme', 'click'):
            handle_payme_payment(order)
        send_order_notification.delay(order.id)

class OrderDetailView(generics.RetrieveAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer

class UserOrdersView(generics.ListAPIView):
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Order.objects.filter(user=self.request.user)

class OrderStatusUpdateView(generics.UpdateAPIView):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
    permission_classes = [IsAuthenticated]

    def perform_update(self, serializer):
        # Role check: only restaurant_owner or delivery can update certain statuses
        user = self.request.user
        order = self.get_object()
        if user.role not in ('restaurant_owner', 'delivery', 'admin') or (user.role == 'restaurant_owner' and order.restaurant.owner != user):
            raise PermissionDenied
        instance = serializer.save()
        send_order_notification.delay(instance.id)

class ApplyPromoView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        order = Order.objects.get(id=id)
        if order.user != request.user:
            raise PermissionDenied
        code = request.data['code']
        try:
            promo = PromoCode.objects.get(code=code, valid_from__lte=timezone.now(), valid_to__gte=timezone.now(), usage_limit__gt=0)
        except PromoCode.DoesNotExist:
            return Response({'error': 'Invalid promo'}, status=status.HTTP_400_BAD_REQUEST)
        if promo.discount_type == 'percent':
            order.discount = order.total_price * (promo.value / 100)
        else:
            order.discount = promo.value
        order.final_price = order.total_price - order.discount
        order.save()
        promo.usage_limit -= 1
        promo.save()
        return Response(OrderSerializer(order).data)

class SplitPaymentView(generics.GenericAPIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, id):
        order = Order.objects.get(id=id)
        if order.user != request.user:
            raise PermissionDenied
        # Placeholder: Assume data has 'amount1', 'method1', 'amount2', 'method2'
        amount1 = request.data['amount1']
        method1 = request.data['method1']
        amount2 = order.final_price - amount1
        method2 = request.data['method2']
        # Handle payments separately
        if method1 == 'stripe':
            handle_stripe_payment(order, amount=amount1)
        # Similar for others
        return Response({'success': True})

class DeliveryAcceptView(generics.CreateAPIView):
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        if self.request.user.role != 'delivery':
            raise PermissionDenied
        order = Order.objects.get(id=self.request.data['order'])
        if order.status != 'preparing':
            raise PermissionDenied("Order not ready for pickup")
        serializer.save(courier=self.request.user, status='accepted', started_at=timezone.now())
        order.status = 'picked'
        order.save()
        send_order_notification.delay(order.id)

class DeliveryLocationUpdateView(generics.UpdateAPIView):
    queryset = Delivery.objects.all()
    serializer_class = DeliverySerializer
    permission_classes = [IsAuthenticated]

    def perform_update(self, serializer):
        if self.request.user != self.get_object().courier:
            raise PermissionDenied
        instance = serializer.save()
        # Broadcast via WebSocket if connected

class PromoCreateView(generics.CreateAPIView):
    serializer_class = PromoCodeSerializer
    permission_classes = [IsOwnerOrAdmin]

    def perform_create(self, serializer):
        serializer.save(created_by=self.request.user)

class AvailablePromoView(generics.ListAPIView):
    serializer_class = PromoCodeSerializer

    def get_queryset(self):
        return PromoCode.objects.filter(valid_to__gte=timezone.now(), usage_limit__gt=0)