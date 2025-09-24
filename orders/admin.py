from django.contrib import admin
from django.db.models import Sum
from .models import Order, OrderItem, Delivery, PromoCode, Subscription, FraudFlag


@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'restaurant', 'total_price', 'discount', 'final_price', 'status', 'payment_method', 'created_at')
    list_filter = ('status', 'payment_method', 'created_at')
    search_fields = ('user__email', 'restaurant__name')
    raw_id_fields = ('user', 'restaurant')
    list_editable = ('status',)
    actions = ['display_total_sales']

    def display_total_sales(self, request, queryset):
        total = queryset.aggregate(Sum('final_price'))['final_price__sum'] or 0
        self.message_user(request, f"Total sales: ${total:.2f}")
    display_total_sales.short_description = "Show total sales for selected orders"


@admin.register(OrderItem)
class OrderItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'menu_item', 'quantity', 'unit_price', 'total_price')
    search_fields = ('order__id', 'menu_item__name')
    raw_id_fields = ('order', 'menu_item')


@admin.register(Delivery)
class DeliveryAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'courier', 'status', 'started_at', 'finished_at', 'rating')
    list_filter = ('status',)
    search_fields = ('order__id', 'courier__email')
    raw_id_fields = ('order', 'courier')
    list_editable = ('status',)


@admin.register(PromoCode)
class PromoCodeAdmin(admin.ModelAdmin):
    list_display = ('id', 'code', 'discount_type', 'value', 'valid_from', 'valid_to', 'usage_limit')
    list_filter = ('discount_type', 'valid_from', 'valid_to')
    search_fields = ('code',)


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ('id', 'user', 'type', 'next_charge_date', 'active')
    list_filter = ('type', 'active')
    search_fields = ('user__email',)
    raw_id_fields = ('user',)


@admin.register(FraudFlag)
class FraudFlagAdmin(admin.ModelAdmin):
    list_display = ('id', 'order', 'reason', 'score', 'flagged_at', 'resolved')
    list_filter = ('resolved',)
    search_fields = ('order__id', 'reason')
    raw_id_fields = ('order',)
    actions = ['mark_resolved']

    def mark_resolved(self, request, queryset):
        queryset.update(resolved=True)
        self.message_user(request, "Selected flags marked as resolved")
    mark_resolved.short_description = "Mark fraud flags as resolved"