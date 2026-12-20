from django.contrib import admin

from .models import Order

@admin.register(Order)
class OrderAdmin(admin.ModelAdmin):
    list_display= (
        "id",
        "total_amount",
        "currency",
        "status",
        "user_id",
        "created_at",
    )
    list_filter = (
        "status",
        "currency",
    )
    search_fields = (
        "id",
        "user_id",
    )