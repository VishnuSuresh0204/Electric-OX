from django.db import models
from django.contrib.auth.models import AbstractUser
from datetime import datetime, timedelta 
# Create your models here.

class Login(AbstractUser):
    usertype=models.CharField(max_length=50,null=True)
    view_password=models.CharField(max_length=50,null=True)


class User(models.Model):
    loginId = models.ForeignKey(Login, on_delete=models.CASCADE, null=True)
    firstName = models.CharField(max_length=100, null=True)
    lastName = models.CharField(max_length=100, null=True)
    email = models.CharField(max_length=100, null=True)
    phone = models.CharField(max_length=100, null=True)
    place = models.CharField(max_length=100, null=True)


class Owner(models.Model):
    loginId=models.ForeignKey(Login,on_delete=models.CASCADE,null=True)
    firstName = models.CharField(max_length=100, null=True)
    lastName = models.CharField(max_length=100, null=True)
    email = models.CharField(max_length=100, null=True)
    phone = models.CharField(max_length=100, null=True)
    place = models.CharField(max_length=100, null=True)
    image = models.FileField(upload_to='file', null=True)
    status = models.CharField(max_length=20,default='Pending')


class Station(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, null=True)
    station_name = models.CharField(max_length=150, null=True)
    location = models.CharField(max_length=150, null=True)
    contact_number = models.CharField(max_length=15, null=True)
    licence_number=models.CharField(max_length=15, null=True)
    operating_hours = models.CharField(max_length=100, null=True)
    charging_types = models.CharField(max_length=200, null=True)
    image = models.FileField(upload_to='file', null=True)
    price=models.CharField(max_length=50,null=True)
    waiting_area = models.CharField(max_length=200, null=True)
    status=models.CharField(max_length=20,default='Pending')
    
class Booking(models.Model):
    owner = models.ForeignKey(Owner, on_delete=models.CASCADE, null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    station = models.ForeignKey(Station, on_delete=models.CASCADE, null=True)
    date = models.DateField()
    start_time = models.TimeField()
    end_time = models.TimeField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2, null=True, blank=True)
    status = models.CharField(max_length=20, default='Pending')

    def calculate_price(self):
        if not self.station or not self.station.price:
            return 0  # Default to 0 if station or price is missing

        try:
            # Convert start and end times to timedelta objects
            start = timedelta(hours=self.start_time.hour, minutes=self.start_time.minute)
            end = timedelta(hours=self.end_time.hour, minutes=self.end_time.minute)

            # Handle cases where booking goes past midnight
            if end < start:
                end += timedelta(days=1)  # Add 24 hours if end time is before start time

            # Calculate duration in hours
            duration_hours = (end - start).total_seconds() / 3600  # Convert to hours

            # Ensure non-negative value
            station_price_per_hour = float(self.station.price)
            total_price = max(duration_hours * station_price_per_hour, 0)  # Prevent negative prices

            return round(total_price, 2)

        except Exception as e:
            print(f"Error calculating price: {e}")
            return 0

    def save(self, *args, **kwargs):
        """Override save method to auto-calculate price before saving"""
        self.total_price = self.calculate_price()
        super().save(*args, **kwargs)

class Feedback(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    station = models.ForeignKey(Station, on_delete=models.CASCADE)
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, null=True, blank=True)
    feedback = models.TextField(null=True, blank=True)