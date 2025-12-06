from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver

class DeliveryAgent(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)

    def __str__(self):
        return self.user.username

class Order(models.Model):
    customer = models.ForeignKey(User, on_delete=models.CASCADE)
    item_name = models.CharField(max_length=100)  # New field
    quantity = models.PositiveIntegerField(default=1)  # New field
    details = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)  # New field
    is_assigned = models.BooleanField(default=False)
    assigned_to = models.ForeignKey(DeliveryAgent, on_delete=models.SET_NULL, null=True, blank=True)

    def __str__(self):
        return f"Order #{self.id} - {self.customer.username}"

@receiver(post_save, sender=User)
def create_delivery_agent(sender, instance, created, **kwargs):
    if created and instance.email.endswith('@vitbhopal.ac.in'):
        DeliveryAgent.objects.create(user=instance)
