from django.db import models
from accounts.models import User

class Restaurant(models.Model):
    id = models.AutoField(primary_key=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_restaurants')
    name = models.CharField(max_length=100)
    address = models.TextField()
    geo = models.CharField(max_length=50)  # e.g., "lat,long"
    rating = models.FloatField(default=0)
    open_hours = models.TextField()  # JSON string or separate model

class MenuItem(models.Model):
    id = models.AutoField(primary_key=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='menu_items')
    name = models.CharField(max_length=100)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    availability = models.BooleanField(default=True)
    calories = models.IntegerField(default=0)
    nutrition = models.TextField(blank=True)
    image_url = models.ImageField(upload_to='menu_images/', blank=True)

class Order(models.Model):
    STATUS_CHOICES = (
        ('new', 'New'),
        ('confirmed', 'Confirmed'),
        ('preparing', 'Preparing'),
        ('picked', 'Picked'),
        ('delivered', 'Delivered'),
    )
    PAYMENT_CHOICES = (
        ('stripe', 'Stripe'),
        ('payme', 'Payme'),
        ('click', 'Click'),
        ('cash', 'Cash on Delivery'),
    )
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='api_orders')
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    final_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    scheduled_for = models.DateTimeField(null=True, blank=True)
    address = models.TextField()
    geo = models.CharField(max_length=50)

class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='order_items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE, related_name='order_items')
    quantity = models.IntegerField(default=1)
    unit_price = models.DecimalField(max_digits=10, decimal_places=2)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    notes = models.TextField(blank=True)

class Delivery(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('en_route', 'En Route'),
        ('delivered', 'Delivered'),
    )
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='deliveries')
    courier = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'delivery'},
                                related_name='api_deliveries')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')
    started_at = models.DateTimeField(null=True)
    finished_at = models.DateTimeField(null=True)
    current_geo = models.CharField(max_length=50, blank=True)
    rating = models.FloatField(default=0)

class PromoCode(models.Model):
    DISCOUNT_TYPE = (
        ('percent', 'Percent'),
        ('fixed', 'Fixed'),
    )
    id = models.AutoField(primary_key=True)
    code = models.CharField(max_length=20, unique=True)
    discount_type = models.CharField(max_length=10, choices=DISCOUNT_TYPE)
    value = models.DecimalField(max_digits=10, decimal_places=2)
    valid_from = models.DateTimeField()
    valid_to = models.DateTimeField()
    usage_limit = models.IntegerField(default=0)
    per_user_limit = models.IntegerField(default=1)

class ChatMessage(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='api_chat_messages')
    sender = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_sent_messages')
    receiver = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_received_messages')
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True)

class Subscription(models.Model):
    TYPE_CHOICES = (
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    )
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='api_subscriptions')
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    next_charge_date = models.DateField()
    active = models.BooleanField(default=True)

class InventoryItem(models.Model):
    id = models.AutoField(primary_key=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE, related_name='inventory_items')
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    threshold = models.IntegerField(default=10)
    unit = models.CharField(max_length=20)
    updated_at = models.DateTimeField(auto_now=True)

class FraudFlag(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='fraud_flags')
    reason = models.TextField()
    score = models.FloatField(default=0)
    flagged_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)

class HeatmapEvent(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='heatmap_events')
    lat = models.FloatField()
    lng = models.FloatField()
    created_at = models.DateTimeField(auto_now_add=True)
