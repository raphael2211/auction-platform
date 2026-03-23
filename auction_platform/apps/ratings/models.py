# apps/ratings/models.py
from django.db import models
from django.conf import settings

class Rating(models.Model):
    RATER_TYPE_CHOICES = [
        ('buyer', 'Buyer'),
        ('seller', 'Seller'),
    ]

    auction = models.ForeignKey('auctions.Auction', on_delete=models.CASCADE, related_name='ratings')
    rater = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ratings_given')
    rated_user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='ratings_received')
    rater_type = models.CharField(max_length=10, choices=RATER_TYPE_CHOICES)
    score = models.PositiveSmallIntegerField()  # e.g., 1-5
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('auction', 'rater')  # one rating per user per auction
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.rater.username} rated {self.rated_user.username} ({self.score})"