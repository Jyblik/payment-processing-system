from django.urls import path

from .views import (OrderCreateAPI, OrderUpdateAPI, OrderListAPI)

urlpatterns = [
    path('orders/', OrderCreateAPI.as_view(), name='order_list_create'),
    path('orders/<uuid:pk>', OrderListAPI.as_view(), name='order_list'),
    path('orders/<uuid:pk>/', OrderUpdateAPI.as_view(), name='order_update'),
]