import uuid
from django.db import models

class Order(models.Model):
    class Status(models.TextChoices):
        PENDING = "pending", "Pending"
        PAID = "paid", "Paid"
        CANCELLED = "cancelled", "Cancelled"

    id = models.UUIDField(
        primary_key=True,
        default=uuid.uuid4,
        editable=False,
    )

    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    
    currency = models.CharField(max_length=3, default="EUR")

    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.PENDING,
    )

    user_id = models.UUIDField()

    created_at = models.DateTimeField(auto_now_add=True)