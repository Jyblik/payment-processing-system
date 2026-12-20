import uuid
from django.db import transaction
from rest_framework.generics import (GenericAPIView, ListCreateAPIView)
from rest_framework.mixins import (RetrieveModelMixin, UpdateModelMixin)
from rest_framework.permissions import IsAuthenticated

from .models import Order
from .serializers import OrderSerializer
from .permission import IsOrderOwner
from .tasks import create_payment
from .authentication import ServiceSecretAuthentication

class OrderCreateAPI(ListCreateAPIView):
    serializer_class=OrderSerializer
    permission_classes=[IsAuthenticated]
    
    def get_queryset(self):
        return Order.objects.filter(user_id=self.request.user.id)

    def perform_create(self, serializer):
        user_id = uuid.UUID(str(self.request.user.id))
        order = serializer.save(user_id=user_id)
        
        # when order is commited
        transaction.on_commit(
            lambda: create_payment.delay(
                user_id=order.user_id,
                order_id=order.id,
                amount=str(order.total_amount),
                currency=order.currency,
            )
        )

class OrderUpdateAPI(GenericAPIView, UpdateModelMixin):
    queryset=Order.objects.all()
    serializer_class=OrderSerializer
    authentication_classes=[ServiceSecretAuthentication]
    permission_classes=[IsAuthenticated]


    def patch(self, request, *args, **kwargs):
        return self.partial_update(request, *args, **kwargs)
    
class OrderListAPI(GenericAPIView, RetrieveModelMixin):
    queryset=Order.objects.all()
    serializer_class=OrderSerializer
    permission_classes=[IsAuthenticated, IsOrderOwner]

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)