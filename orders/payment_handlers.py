import stripe
import requests
from django.conf import settings

stripe.api_key = settings.STRIPE_SECRET_KEY

def handle_stripe_payment(order):
    try:
        payment_intent = stripe.PaymentIntent.create(
            amount=int(order.final_price * 100),
            currency='usd',
            metadata={'order_id': order.id}
        )
        # Save client_secret or handle webhook for confirmation
    except Exception as e:
        raise ValueError(str(e))

def handle_payme_payment(order):
    # Payme API call example
    response = requests.post(
        'https://payme.uz/api/payment/create',  # Adapt URL
        headers={'Authorization': f'Bearer {settings.PAYME_API_KEY}'},
        json={'amount': order.final_price, 'order_id': order.id}
    )
    if response.status_code != 200:
        raise ValueError('Payment failed')
    # Handle response