from django.contrib import admin

from .models import Payment

@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display= (
        "id",
        "user_id",
        "order_id",
        "amount",
        "currency",
        "status",
        "payment_method",
        "created_at",
        "updated_at",
    )
    list_filter = (
        "status",
        "currency",
        "payment_method",
    )
    search_fields = (
        "id",
        "user_id",
        "order_id",
    )