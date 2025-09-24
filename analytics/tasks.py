from celery import shared_task
from orders.models import Order
from .models import HeatmapEvent
from django.utils import timezone
from datetime import timedelta

@shared_task
def collect_weekly_analytics():
    last_week = timezone.now() - timedelta(days=7)
    sales = Order.objects.filter(created_at__gte=last_week).aggregate(Sum('final_price'))
    # Save or email report
    print(f"Weekly sales: {sales}")

@shared_task
def collect_monthly_analytics():
    last_month = timezone.now() - timedelta(days=30)
    # Similar
    pass