from django.db import models
from accounts.models import User

class Restaurant(models.Model):
    id = models.AutoField(primary_key=True)
    owner = models.ForeignKey(User, on_delete=models.CASCADE, related_name='restaurants')
    name = models.CharField(max_length=100)
    address = models.TextField()
    geo = models.CharField(max_length=50)  # e.g., "lat,long"
    rating = models.FloatField(default=0)
    open_hours = models.TextField()  # JSON string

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

class InventoryItem(models.Model):
    id = models.AutoField(primary_key=True)
    restaurant = models.ForeignKey(Restaurant, on_delete=models.CASCADE)
    name = models.CharField(max_length=100)
    quantity = models.IntegerField()
    threshold = models.IntegerField(default=10)
    unit = models.CharField(max_length=20)
    updated_at = models.DateTimeField(auto_now=True)