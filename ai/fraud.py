def detect_fraud(order_id):
    # Basic rule: if total_price > 1000, flag
    order = Order.objects.get(id=order_id)
    score = 0.8 if order.total_price > 1000 else 0.2
    FraudFlag.objects.create(order=order, reason='High amount', score=score)
    return score