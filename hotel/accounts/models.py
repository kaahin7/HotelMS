from django.contrib.auth.models import User
from django.db import models


class StaffProfile(models.Model):
    POSITION_CHOICES = [
        ('Admin', 'Admin'),
        ('Manager', 'Manager'),
        ('Receptionist', 'Receptionist'),
        ('Housekeeping', 'Housekeeping'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='staff_profile')
    position = models.CharField(max_length=30, choices=POSITION_CHOICES)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.user.get_full_name() or self.user.username} ({self.position})"
