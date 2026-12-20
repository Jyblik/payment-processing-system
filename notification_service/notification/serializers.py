from rest_framework import serializers

class NotificationSerializer(serializers.Serializer):
    id = serializers.CharField(read_only=True)
    user_id = serializers.CharField()
    payment_id = serializers.CharField()
    order_id = serializers.CharField()
    amount = serializers.CharField()
    currency = serializers.CharField()
    event_type = serializers.CharField()