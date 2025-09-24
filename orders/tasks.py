from celery import shared_task
from .models import PromoCode, Subscription, Order
from django.utils import timezone

@shared_task
def check_promo_expiration():
    PromoCode.objects.filter(valid_to__lt=timezone.now()).update(usage_limit=0)

@shared_task
def create_subscription_orders():
    subs = Subscription.objects.filter(active=True, next_charge_date=timezone.today())
    for sub in subs:
        # Create recurring order placeholder
        Order.objects.create(user=sub.user, total_price=0, final_price=0, status='new', payment_method='stripe')
        sub.next_charge_date += timedelta(days=30 if sub.type == 'monthly' else 365)
        sub.save()

@shared_task
def run_fraud_scoring(order_id):
    from ai.fraud import detect_fraud
    detect_fraud(order_id)