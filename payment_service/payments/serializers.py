from rest_framework import serializers

from .models import Payment

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model=Payment
        fields=["id", "user_id", "order_id", "amount", "currency", "status", "payment_method", "created_at", "updated_at"]
        read_only_fields=["id", "status", "created_at", "updated_at"]
    
    def validate_amount(self, amount):
        if(amount > 0):
            return amount
        raise ValueError("Amount must be greater that 0")