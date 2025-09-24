from django.db import models
from django.contrib.auth.models import AbstractUser

class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('customer', 'Customer'),
        ('restaurant_owner', 'Restaurant Owner'),
        ('delivery', 'Delivery'),
    )
    id = models.AutoField(primary_key=True)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=15, blank=True)
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='customer')
    loyalty_points = models.IntegerField(default=0)
    til = models.CharField(max_length=2, default='uz')  # Language
    theme = models.CharField(max_length=10, default='light')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']  # For createsuperuser