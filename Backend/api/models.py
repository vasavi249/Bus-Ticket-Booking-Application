from django.db import models

class Passenger(models.Model):
    passenger_id = models.AutoField(primary_key=True)
    full_name = models.CharField(max_length=255)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)
    gender = models.CharField(max_length=10)
    address = models.TextField()
    password = models.CharField(max_length=255)

    def __str__(self):
        return self.full_name

class Bus(models.Model):
    bus_id = models.AutoField(primary_key=True)
    bus_name = models.CharField(max_length=255)
    bus_number = models.CharField(max_length=50, unique=True)
    bus_type = models.CharField(max_length=50)
    total_seats = models.IntegerField()
    operator_name = models.CharField(max_length=255)

    def __str__(self):
        return f"{self.bus_name} ({self.bus_number})"

class Route(models.Model):
    route_id = models.AutoField(primary_key=True)
    bus_name = models.CharField(max_length=255)
    source = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    departure_time = models.TimeField()
    arrival_time = models.TimeField()
    fare = models.FloatField()

    def __str__(self):
        return f"{self.source} to {self.destination}"

class Booking(models.Model):
    booking_id = models.AutoField(primary_key=True)
    passenger_name = models.CharField(max_length=255)
    bus_name = models.CharField(max_length=255)
    source = models.CharField(max_length=255)
    destination = models.CharField(max_length=255)
    journey_date = models.DateField()
    seat_number = models.CharField(max_length=50)
    ticket_price = models.FloatField()
    booking_status = models.CharField(max_length=50)

    def __str__(self):
        return f"Booking {self.booking_id} - {self.passenger_name}"

class Payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    booking_id = models.IntegerField()
    passenger_name = models.CharField(max_length=255)
    amount = models.FloatField()
    payment_method = models.CharField(max_length=50)
    payment_status = models.CharField(max_length=50)
    transaction_id = models.CharField(max_length=255)

    def __str__(self):
        return f"Payment {self.payment_id} for Booking {self.booking_id}"
