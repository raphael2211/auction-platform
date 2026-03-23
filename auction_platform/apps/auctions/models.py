from django.db import models
from django.conf import settings
from django.utils import timezone
from apps.core.models import BaseModel

class Auction(BaseModel):
    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('pending', 'Pending Approval'),
        ('approved', 'Approved'),
        ('live', 'Live'),
        ('ended', 'Ended'),
        ('cancelled', 'Cancelled'),
        ('sold', 'Sold'),
    ]
    AUCTION_TYPE_CHOICES = [
        ('normal', 'Normal'),
        ('elite', 'Elite'),
    ]

    vehicle = models.ForeignKey('vehicles.Vehicle', on_delete=models.PROTECT, related_name='auctions')
    seller = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.PROTECT, related_name='auctions_as_seller')
    title = models.CharField(max_length=255)
    description = models.TextField()
    starting_price = models.DecimalField(max_digits=10, decimal_places=2)
    reserve_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    current_price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()
    extended_until = models.DateTimeField(null=True, blank=True)  # anti‑sniping
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    auction_type = models.CharField(max_length=20, choices=AUCTION_TYPE_CHOICES, default='normal')
    is_approved = models.BooleanField(default=False)
    approved_by = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, on_delete=models.SET_NULL, related_name='approved_auctions')
    rejection_reason = models.TextField(blank=True)
    winner = models.ForeignKey(settings.AUTH_USER_MODEL, null=True, blank=True, on_delete=models.SET_NULL, related_name='won_auctions')
    deposit_percentage = models.DecimalField(max_digits=5, decimal_places=2, default=5.00)

    def __str__(self):
        return self.title