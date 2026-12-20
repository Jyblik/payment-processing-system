from .models import Payment

class PaymentEvent():
    def __init__(self, user_id, payment_id, order_id, amount, currency):
        self.user_id = str(user_id)
        self.payment_id = str(payment_id)
        self.order_id = str(order_id)
        #self.email = email
        self.amount = str(amount)
        self.currency = currency
        self.event_type = Payment.Status.PROCESSING
    
    def get_dict(self):
        return {
            "user_id": self.user_id,
            "payment_id": self.payment_id,
            "order_id": self.order_id,
            #"email": self.email,
            "amount": self.amount,
            "currency": self.currency,
            "event_type": self.event_type
        }
    
class PaymentSucceeded(PaymentEvent):
    def __init__(self, user_id, payment_id, order_id, amount, currency):
        super().__init__(user_id, payment_id, order_id, amount, currency)
        self.event_type = Payment.Status.SUCCEEDED

class PaymentCancelled(PaymentEvent):
    def __init__(self, user_id, payment_id, order_id, amount, currency):
        super().__init__(user_id, payment_id, order_id, amount, currency)
        self.event_type = Payment.Status.CANCELLED