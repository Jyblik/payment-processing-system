import os
import httpx
import smtplib
import logging

from django.conf import settings
from pathlib import Path
from dotenv import load_dotenv
from email.message import EmailMessage
from string import Formatter

load_dotenv()
SMTP_HOST = os.getenv("SMTP_HOST")
SMTP_PORT = int(os.getenv("SMTP_PORT"))
SMTP_USER = os.getenv("SMTP_USER")
SMTP_PASSWORD = os.getenv("SMTP_PASSWORD")

p = Path(__file__).resolve().parent / "templates" / "payment_email.txt"
USER_SERVICE_URL = os.environ["USER_SERVICE_URL"]

def create_body(body):
    with open(p, "r", encoding="utf-8") as f:
        text = f.read()

    for _, field_name, _, _ in Formatter().parse(text):
        if field_name not in body and field_name is not None:
            raise ValueError(field_name)

    for key, value in body.items():
        text = text.replace(f"{{{key}}}", str(value))

    return text

def create_email(sender, recipient, subject, body):
    message = EmailMessage()
    message["From"], message["To"], message["Subject"] = sender, recipient, subject

    text = create_body(body)
    message.set_content(text)

    return message

def send_email(message):
    try:
        with smtplib.SMTP(host=SMTP_HOST, port=SMTP_PORT, timeout=10) as smtp:
            smtp.ehlo() # helo - what needed -> starttls or auth
            smtp.starttls() # enable TLS
            smtp.ehlo() # helo - to start server session
            smtp.login(SMTP_USER, SMTP_PASSWORD)

            email = smtp.send_message(message)
            return email
    except smtplib.SMTPResponseException as exc:
        logging.exception("SMTP Exception %s: %s", exc.smtp_code, exc.smtp_error)
        raise
    except OSError:
        logging.exception("Connection Exception")
        raise

# IMPROVEMENTS task AsyncClient GET {user_id} -> email
def get_user_email(user_id):
    try:
        responce = httpx.get(
            f"{USER_SERVICE_URL}/api/users/retrieve/{user_id}/",
            headers={
                "X-Service-Secret": settings.ORDER_SERVICE_SECRET,
            },
            timeout=10,
        )

        responce.raise_for_status()
        return responce.json()["email"]

    except httpx.HTTPError:
        raise