from django.core.exceptions import ValidationError
from django.db import models

from customers.models import Customer
from rooms.models import Room


class Reservation(models.Model):
    STATUS_CHOICES = [
        ('Booked', 'Booked'),
        ('Checked-in', 'Checked-in'),
        ('Checked-out', 'Checked-out'),
        ('Cancelled', 'Cancelled'),
    ]
    reservation_id = models.AutoField(primary_key=True)
    reservation_date = models.DateField(auto_now_add=True)
    check_in_date = models.DateField()
    check_out_date = models.DateField()
    customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
    room = models.ForeignKey(Room, on_delete=models.CASCADE)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Booked')

    def clean(self):
        super().clean()
        overlapping = Reservation.objects.filter(room=self.room, status__in=['Booked', 'Checked-in']).exclude(pk=self.pk)
        if self.check_in_date < self.check_out_date:
            overlapping = overlapping.filter(check_in_date__lt=self.check_out_date, check_out_date__gt=self.check_in_date)
            if overlapping.exists():
                raise ValidationError('This room is already reserved for the requested dates.')
        else:
            raise ValidationError('Check-out date must be after check-in date.')

    def __str__(self):
        return f"Reservation {self.reservation_id}"
