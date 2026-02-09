from django.db import models

class Bus(models.Model):
    bus_name = models.CharField(max_length=100)
    source = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    travel_date = models.DateField()
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    total_seats = models.IntegerField()
    fare = models.DecimalField(max_digits=7, decimal_places=2)

    def __str__(self):
        return f"{self.bus_name} ({self.source} → {self.destination})"

from django.contrib.auth.models import User

class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    bus = models.ForeignKey('Bus', on_delete=models.CASCADE)
    seat_number = models.CharField(max_length=10)  # Store as string like "A1"
    booked_at = models.DateTimeField(auto_now_add=True)
    is_paid = models.BooleanField(default=False)  # New field to track payment status

    def __str__(self):
        return f"{self.user.username} - {self.bus.bus_name} - Seat {self.seat_number}"

from django.db import models
from django.contrib.auth.models import User

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comments = models.TextField(blank=True)
    submitted_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.rating} stars"
