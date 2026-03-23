from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    email = models.EmailField(unique=True)
    # KYC & verification
    kyc_level = models.CharField(
        max_length=20,
        choices=[('basic', 'Basic'), ('elite', 'Elite')],
        default='basic'
    )
    is_verified_seller = models.BooleanField(default=False)
    kyc_documents = models.FileField(upload_to='kyc/', blank=True)
    kyc_verified_at = models.DateTimeField(null=True, blank=True)
    stripe_customer_id = models.CharField(max_length=100, blank=True)

    # Proof of funds (for elite bidders)
    proof_of_funds = models.FileField(upload_to='proof_of_funds/', blank=True)
    funds_verified_until = models.DateTimeField(null=True, blank=True)

    # Contact & security
    phone_number = models.CharField(max_length=20, blank=True)
    phone_verified = models.BooleanField(default=False)
    email_verified = models.BooleanField(default=False)

    # Email verification token (used during registration)
    email_verification_token = models.CharField(max_length=255, blank=True)

    # Timestamps
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username