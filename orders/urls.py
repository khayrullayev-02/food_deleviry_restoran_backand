from django.urls import path
from .views import (
    OrderCreateView, OrderDetailView, UserOrdersView, OrderStatusUpdateView,
    ApplyPromoView, SplitPaymentView, DeliveryAcceptView, DeliveryLocationUpdateView,PromoCreateView, AvailablePromoView
)

urlpatterns = [
    path('', OrderCreateView.as_view(), name='order-create'),
    path('<int:id>/', OrderDetailView.as_view(), name='order-detail'),
    path('me/', UserOrdersView.as_view(), name='user-orders'),
    path('<int:id>/status/', OrderStatusUpdateView.as_view(), name='order-status'),
    path('<int:id>/apply-promo/', ApplyPromoView.as_view(), name='apply-promo'),
    path('<int:id>/split-payment/', SplitPaymentView.as_view(), name='split-payment'),
    path('deliveries/accept/', DeliveryAcceptView.as_view(), name='delivery-accept'),
    path('deliveries/<int:id>/location/', DeliveryLocationUpdateView.as_view(), name='delivery-location'),
    path('promos/', PromoCreateView.as_view(), name='promo-create'),
    path('promos/available/', AvailablePromoView.as_view(), name='promo-available'),
]