import os
import httpx
import smtplib
import logging

from celery import shared_task

from .serializers import NotificationSerializer
from .repositories import (create_notification, serialize_notification)
from .email_service import (create_email, send_email, get_user_email)

SMTP_FROM = os.environ["SMTP_FROM"]

@shared_task(bind=True, max_retries=3,)
def notification_payment_event(self, event_data):
    serializer = NotificationSerializer(data=event_data)
    serializer.is_valid(raise_exception=True)

    notification = create_notification(serializer.validated_data)
    notification = serialize_notification(notification)

    try:
        email = get_user_email(notification["user_id"])
    except httpx.HTTPError as exc:
        raise self.retry(
            exc=exc,
            countdown=5
        )
    message = create_email(SMTP_FROM, email, "Order Information", notification)
    try:
        result = send_email(message)
        if not result:
            logging.info("No recipients were rejected by the SMTP server")
        else:
            logging.warning("Rejected recipients: %s", result)
    except smtplib.SMTPResponseException as exc:
        if exc.smtp_code in (421, 450, 451, 452):
            raise self.retry(
                exc=exc,
                countdown=5
            )
        raise
    except OSError as exc:
        raise self.retry(
            exc=exc,
            countdown=5
        )


    return NotificationSerializer(notification).data