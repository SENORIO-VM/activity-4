from django.urls import path
from .views import manage_orders

urlpatterns = [
    path('orders', manage_orders),
]