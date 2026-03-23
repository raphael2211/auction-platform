# apps/bidding/models.py
from django.db import models
from django.conf import settings

class Bid(models.Model):
    STATUS_CHOICES = [
        ('active', 'Active'),
        ('outbid', 'Outbid'),
        ('winning', 'Currently Winning'),
        ('lost', 'Lost'),
        ('won', 'Won'),
    ]

    auction = models.ForeignKey('auctions.Auction', on_delete=models.CASCADE, related_name='bids')
    bidder = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='bids')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    max_auto_bid = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)  # proxy bidding limit
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='active')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-amount', 'created_at']

    def __str__(self):
        return f"{self.bidder.username} - {self.amount} on {self.auction.title}"