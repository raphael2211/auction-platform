# apps/notifications/models.py
from django.db import models
from django.conf import settings

class Notification(models.Model):
    NOTIFICATION_TYPES = [
        ('bid', 'Bid Placed'),
        ('outbid', 'Outbid'),
        ('auction_ending', 'Auction Ending Soon'),
        ('auction_won', 'Auction Won'),
        ('auction_lost', 'Auction Lost'),
        ('listing_approved', 'Listing Approved'),
        ('listing_rejected', 'Listing Rejected'),
        ('payment_received', 'Payment Received'),
        ('escrow_released', 'Escrow Released'),
        ('dispute_opened', 'Dispute Opened'),
        ('system', 'System Message'),
    ]

    recipient = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='notifications')
    notification_type = models.CharField(max_length=30, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=255)
    message = models.TextField()
    link = models.CharField(max_length=255, blank=True)  # URL to relevant page (e.g., auction detail)
    is_read = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.notification_type} for {self.recipient.username}"