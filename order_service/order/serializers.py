from rest_framework import serializers
from decimal import Decimal, ROUND_HALF_UP

from .models import Order

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model=Order
        fields=["id","total_amount", "currency", "user_id", "status", "created_at"]
        read_only_fields=["id", "created_at", "user_id"]
    def validate_total_amount(self, value):
        tax = value * Decimal("0.08")
        value = value - tax
        return value.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)
