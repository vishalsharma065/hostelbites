# accounts/admin.py
from django.contrib import admin
from .models import Order, DeliveryAgent

admin.site.register(Order)
admin.site.register(DeliveryAgent)
