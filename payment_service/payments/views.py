from django.db import transaction
from rest_framework.viewsets import ModelViewSet
from rest_framework.permissions import IsAuthenticated

from .models import Payment
from .serializers import PaymentSerializer
from .authentication import ServiceSecretAuthentication
from .tasks import process_payment

class PaymentAPI(ModelViewSet):
    queryset=Payment.objects.all()
    serializer_class=PaymentSerializer
    http_method_names=["get", "post", "head", "options"]
    authentication_classes=[ServiceSecretAuthentication]
    permission_classes=[IsAuthenticated]

    def perform_create(self, serializer):
        payment=serializer.save(status=Payment.Status.PENDING)

        transaction.on_commit(
            lambda: process_payment.delay(str(payment.id))
        )