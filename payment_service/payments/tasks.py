import random
from celery import shared_task, current_app
from django.db import transaction

from .models import Payment
from .events import (PaymentSucceeded, PaymentCancelled)

@shared_task
def process_payment(payment_id):
    with transaction.atomic():
        payment = Payment.objects.select_for_update().get(id=payment_id)
        if payment.status != Payment.Status.PENDING:
            return
        payment.status = Payment.Status.PROCESSING
        payment.save(update_fields=["status"])

        success = random.choice([True, True, True, False])

        if success:
            payment.status = Payment.Status.SUCCEEDED
            event = PaymentSucceeded(payment.user_id, payment_id, payment.order_id, payment.amount, payment.currency)
        else:
            payment.status = Payment.Status.CANCELLED
            event = PaymentCancelled(payment.user_id, payment_id, payment.order_id, payment.amount, payment.currency)
        
        payment.save(update_fields=["status"])
        event_data = event.get_dict()
    
    transaction.on_commit(
        lambda: current_app.send_task(
            "order.tasks.order_payment_event",
            args=[event_data],
            queue="order_q",
        )
    )
    transaction.on_commit(
        lambda: current_app.send_task(
            "notification.tasks.notification_payment_event",
            args=[event_data],
            queue="notification_q",
        )
    )