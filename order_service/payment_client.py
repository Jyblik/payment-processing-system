import httpx

PAYMENT_SERVICE_URL="http://payments-web:8000"

def create_payment(order_id, amount, currency, authorization):
    print("Calling Payment Service...", flush=True)
    responce = httpx.post(
        f"{PAYMENT_SERVICE_URL}/api/payments/",
        headers={
            "Authorization": authorization,
        },
        json={
            "order_id": str(order_id),
            "amount": str(amount),
            "currency": currency,
            "payment_method": "CARD",
        },
    )

    responce.raise_for_status()

    return responce.json()