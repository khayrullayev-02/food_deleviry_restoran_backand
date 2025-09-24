from celery import shared_task
from analytics.views import SalesAnalyticsView  # For scheduling
# Add tasks for promo expiration, subscription creation, AI training (placeholders)
@shared_task
def check_promo_expiration():
    from api.models import PromoCode
    PromoCode.objects.filter(valid_to__lt=timezone.now()).update(usage_limit=0)

@shared_task
def train_ai_model():
    pass  # Integrate ML if needed