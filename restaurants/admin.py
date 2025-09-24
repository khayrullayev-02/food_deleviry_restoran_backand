from django.contrib import admin
from .models import Restaurant, MenuItem, InventoryItem


@admin.register(Restaurant)
class RestaurantAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'owner', 'address', 'rating', 'open_hours')
    list_filter = ('rating',)
    search_fields = ('name', 'address', 'owner__email')
    raw_id_fields = ('owner',)  # For efficient foreign key selection


@admin.register(MenuItem)
class MenuItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'restaurant', 'price', 'availability', 'calories')
    list_filter = ('availability', 'restaurant')
    search_fields = ('name', 'description')
    raw_id_fields = ('restaurant',)


@admin.register(InventoryItem)
class InventoryItemAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'restaurant', 'quantity', 'threshold', 'updated_at')
    list_filter = ('restaurant',)
    search_fields = ('name',)
    raw_id_fields = ('restaurant',)
    actions = ['notify_low_inventory']

    def notify_low_inventory(self, request, queryset):
        for item in queryset:
            if item.quantity <= item.threshold:
                # Placeholder: Could trigger Celery task for notification
                self.message_user(request, f"Low inventory for {item.name}: {item.quantity} remaining")
    notify_low_inventory.short_description = "Notify low inventory items"