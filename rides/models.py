from django.db import models
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError
from .utils import calculate_distance, calculate_price

class Vehicle(models.Model):
    driver = models.OneToOneField(User, on_delete=models.CASCADE, related_name='vehicle')
    model = models.CharField(max_length=100)
    plate = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.model} ({self.plate})"

class Ride(models.Model):
    STATUS_CHOICES = (
        ('REQUESTED', 'Requested'),
        ('ACCEPTED', 'Accepted'),
        ('STARTED', 'Started'),
        ('COMPLETED', 'Completed'),
        ('CANCELLED', 'Cancelled'),
    )

    rider = models.ForeignKey(User, on_delete=models.CASCADE, related_name='rides_as_rider')
    driver = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True, related_name='rides_as_driver')
    
    origin_lat = models.DecimalField(max_digits=9, decimal_places=6)
    origin_lng = models.DecimalField(max_digits=9, decimal_places=6)
    dest_lat = models.DecimalField(max_digits=9, decimal_places=6)
    dest_lng = models.DecimalField(max_digits=9, decimal_places=6)
    
    origin_address = models.CharField(max_length=255)
    dest_address = models.CharField(max_length=255)
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='REQUESTED')
    price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    
    requested_at = models.DateTimeField(auto_now_add=True)
    accepted_at = models.DateTimeField(null=True, blank=True)
    started_at = models.DateTimeField(null=True, blank=True)
    completed_at = models.DateTimeField(null=True, blank=True)

    def clean(self):
        if self.status == 'ACCEPTED' and not self.driver:
            raise ValidationError("Ride cannot be accepted without a driver.")
        
        # Simple status transition check (can be expanded)
        if self.pk:
            old_status = Ride.objects.get(pk=self.pk).status
            if old_status == 'COMPLETED' and self.status != 'COMPLETED':
                raise ValidationError("Cannot change status of a completed ride.")
            if old_status == 'CANCELLED' and self.status != 'CANCELLED':
                raise ValidationError("Cannot change status of a cancelled ride.")

    def save(self, *args, **kwargs):
        if not self.price and self.origin_lat and self.dest_lat:
            dist = calculate_distance(self.origin_lat, self.origin_lng, self.dest_lat, self.dest_lng)
            self.price = calculate_price(dist)
        super().save(*args, **kwargs)

    def __str__(self):
        return f"Ride #{self.id} - {self.status}"

class Payment(models.Model):
    STATUS_CHOICES = (
        ('PENDING', 'Pending'),
        ('PAID', 'Paid'),
    )
    ride = models.OneToOneField(Ride, on_delete=models.CASCADE, related_name='payment')
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Payment for Ride #{self.ride.id} - {self.status}"
