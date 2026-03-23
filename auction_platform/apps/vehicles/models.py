from django.db import models
from django.conf import settings
from apps.core.models import BaseModel  # if you have a base model with timestamps

class Vehicle(BaseModel):
    CAR_TYPE_CHOICES = [
        ('normal', 'Normal'),
        ('classic', 'Classic'),
        ('rare', 'Rare'),
        ('remodeled', 'Remodeled'),
    ]

    owner = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='vehicles')
    make = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    vin = models.CharField(max_length=50, blank=True, unique=True)
    mileage = models.IntegerField()
    car_type = models.CharField(max_length=20, choices=CAR_TYPE_CHOICES, default='normal')
    condition_report = models.TextField(blank=True)
    specifications = models.JSONField(default=dict)
    ownership_history = models.TextField(blank=True)
    service_records = models.TextField(blank=True)
    inspection_report = models.FileField(upload_to='inspections/', blank=True)
    provenance_documents = models.FileField(upload_to='provenance/', blank=True)

    def __str__(self):
        return f"{self.year} {self.make} {self.model}"