from django.db import models

from reservations.models import Reservation


class Payment(models.Model):
    payment_id = models.AutoField(primary_key=True)
    payment_date = models.DateField(auto_now_add=True)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)

    def __str__(self):
        return f"Payment {self.payment_id}"


class ServiceCharge(models.Model):
    DEPARTMENT_CHOICES = [
        ('Restaurant', 'Restaurant'),
        ('Spa', 'Spa'),
        ('Laundry', 'Laundry'),
    ]
    charge_id = models.AutoField(primary_key=True)
    reservation = models.ForeignKey(Reservation, on_delete=models.CASCADE)
    description = models.CharField(max_length=150)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    department = models.CharField(max_length=30, choices=DEPARTMENT_CHOICES)

    def __str__(self):
        return self.description
