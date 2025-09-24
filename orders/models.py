from django.db import models
from accounts.models import User
from restaurants.models import Restaurant, MenuItem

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
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='orders')
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    discount = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    final_price = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='new')
    payment_method = models.CharField(max_length=20, choices=PAYMENT_CHOICES)
    scheduled_for = models.DateTimeField(null=True, blank=True)
    address = models.TextField()
    geo = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='items')
    menu_item = models.ForeignKey(MenuItem, on_delete=models.CASCADE)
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
    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name='delivery')
    courier = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, limit_choices_to={'role': 'delivery'})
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
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)  # Admin or owner

class Subscription(models.Model):
    TYPE_CHOICES = (
        ('monthly', 'Monthly'),
        ('yearly', 'Yearly'),
    )
    id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)
    next_charge_date = models.DateField()
    active = models.BooleanField(default=True)

class FraudFlag(models.Model):
    id = models.AutoField(primary_key=True)
    order = models.ForeignKey(Order, on_delete=models.CASCADE)
    reason = models.TextField()
    score = models.FloatField(default=0)
    flagged_at = models.DateTimeField(auto_now_add=True)
    resolved = models.BooleanField(default=False)