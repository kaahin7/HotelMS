from django.db import models


class Room(models.Model):
    ROOM_TYPE_CHOICES = [
        ('Single', 'Single'),
        ('Double', 'Double'),
        ('Suite', 'Suite'),
        ('Deluxe', 'Deluxe'),
    ]
    STATUS_CHOICES = [
        ('Clean', 'Clean'),
        ('Dirty', 'Dirty'),
        ('Occupied', 'Occupied'),
        ('Maintenance', 'Maintenance'),
    ]
    room_id = models.AutoField(primary_key=True)
    room_number = models.CharField(max_length=20, unique=True)
    room_type = models.CharField(max_length=20, choices=ROOM_TYPE_CHOICES)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Clean')
    image = models.ImageField(upload_to='rooms/', blank=True, null=True)

    def __str__(self):
        return f"Room {self.room_number}"
