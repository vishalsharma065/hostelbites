# accounts/signals.py

from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User
from .models import DeliveryAgent

@receiver(post_save, sender=User)
def create_delivery_agent(sender, instance, created, **kwargs):
    if created and not DeliveryAgent.objects.filter(user=instance).exists():
        DeliveryAgent.objects.create(user=instance)
