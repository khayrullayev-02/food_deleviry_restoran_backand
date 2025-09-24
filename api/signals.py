from django.db.models.signals import pre_save
from django.dispatch import receiver
from orders.models import Order
from auditlog.registry import auditlog
from orders.models import Delivery

# Register models for audit logging
auditlog.register(Order)
auditlog.register(Delivery)

@receiver(pre_save, sender=Order)
def log_status_change(sender, instance, **kwargs):
    if instance.pk:
        old = sender.objects.get(pk=instance.pk)
        if old.status != instance.status:
            # Log change (auditlog handles it)
            pass