from django.db.models.signals import post_save
from django.dispatch import receiver
from .models import Wallet
from apps.accounts.models import User

ELITE_THRESHOLD = 150000  # in dollars (or your currency)

@receiver(post_save, sender=Wallet)
def update_user_elite_status(sender, instance, **kwargs):
    user = instance.user
    if instance.balance >= ELITE_THRESHOLD:
        if user.kyc_level != 'elite':
            user.kyc_level = 'elite'
            user.save(update_fields=['kyc_level'])
    else:
        if user.kyc_level != 'basic':
            user.kyc_level = 'basic'
            user.save(update_fields=['kyc_level'])