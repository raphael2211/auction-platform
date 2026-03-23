# apps/payments/models.py
from django.db import models
from django.conf import settings
from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType

class Wallet(models.Model):
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='wallet')
    balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    locked_balance = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    currency = models.CharField(max_length=3, default='USD')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s wallet (balance: {self.balance})"


class Transaction(models.Model):
    TYPE_CHOICES = [
        ('deposit', 'Deposit'),
        ('withdrawal', 'Withdrawal'),
        ('bid_lock', 'Bid Lock'),
        ('bid_unlock', 'Bid Unlock'),
        ('escrow_hold', 'Escrow Hold'),
        ('escrow_release', 'Escrow Release'),
        ('penalty', 'Penalty (Default)'),
    ]

    wallet = models.ForeignKey(Wallet, on_delete=models.CASCADE, related_name='transactions')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    balance_after = models.DecimalField(max_digits=10, decimal_places=2)
    type = models.CharField(max_length=20, choices=TYPE_CHOICES)

    # Generic relation to link to Bid or Escrow
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE, null=True, blank=True)
    object_id = models.PositiveIntegerField(null=True, blank=True)
    related_object = GenericForeignKey('content_type', 'object_id')

    description = models.CharField(max_length=255, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.type} of {self.amount} - {self.created_at.date()}"


class Escrow(models.Model):
    STATUS_CHOICES = [
        ('held', 'Held'),
        ('released', 'Released to Seller'),
        ('refunded', 'Refunded to Buyer'),
        ('disputed', 'Disputed'),
    ]

    auction = models.OneToOneField('auctions.Auction', on_delete=models.CASCADE, related_name='escrow')
    buyer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='escrows_as_buyer')
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='escrows_as_seller')
    amount = models.DecimalField(max_digits=10, decimal_places=2)  # final sale price
    deposit_locked = models.DecimalField(max_digits=10, decimal_places=2)  # deposit taken from buyer

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='held')

    # Release conditions
    buyer_confirmed_delivery = models.BooleanField(default=False)
    delivery_confirmed_at = models.DateTimeField(null=True, blank=True)

    # Dispute handling
    is_disputed = models.BooleanField(default=False)
    dispute_reason = models.TextField(blank=True)
    dispute_opened_at = models.DateTimeField(null=True, blank=True)
    dispute_resolved_at = models.DateTimeField(null=True, blank=True)
    resolution_notes = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Escrow for auction {self.auction.id} - {self.status}"