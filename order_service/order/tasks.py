import os
import httpx
from django.conf import settings
from celery import shared_task

from .models import Order

PAYMENT_SERVICE_URL=os.environ["PAYMENT_SERVICE_URL"]

@shared_task(bind=True, max_retries=3,)
def create_payment(self, user_id, order_id, amount, currency):
    try:
        responce = httpx.post(
            f"{PAYMENT_SERVICE_URL}/api/payments/",
            headers={
                "X-Service-Secret": settings.ORDER_SERVICE_SECRET,
            },
            json={
                "user_id": str(user_id),
                "order_id": str(order_id),
                "amount": str(amount),
                "currency": currency,
                "payment_method": "CARD",
            },
            timeout=10,
        )

        responce.raise_for_status()

        return responce.json()
    
    except httpx.HTTPError as exc:
        raise self.retry(
            exc=exc,
            countdown=5,
        )

@shared_task(bind=True, max_retries=3,)
def order_payment_event(self, event_data):
    try:
        order = Order.objects.get(id=event_data["order_id"])
    except Order.DoesNotExist as exc:
        raise self.retry(
            exc=exc,
            countdown=5,
        )
    
    if event_data["event_type"] == "succeeded":
        order.status = Order.Status.PAID
    elif event_data["event_type"] == "cancelled":
        order.status = Order.Status.CANCELLED
    else:
        raise ValueError("Unknown value")

    order.save(update_fields=["status"])