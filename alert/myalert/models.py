from django.db import models

from django.contrib.auth.models import User


class Profile(models.Model):
    ROLE_CHOICES = [
        ('CADET', 'Cadet'),
        ('USER', 'Ordinary User'),
        ('ADMIN', 'Intelligence Admin'),
        ('STAFF', 'Staff'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    role = models.CharField(max_length=10, choices=ROLE_CHOICES)
    phone = models.CharField(max_length=20, blank=True)

    def __str__(self):
        return f"{self.user.username} ({self.role})"

#add staff

class Staff(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    phone = models.CharField(max_length=20)

    def __str__(self):
        return self.name
    
#add cadet
class Cadet(models.Model):
    name = models.CharField(max_length=100)
    intake = models.CharField(max_length=20)
    location = models.CharField(max_length=100)
    issue = models.CharField(max_length=200)

    def __str__(self):
        return self.name


class Notification(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

class Location(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True)
    latitude = models.FloatField()
    longitude = models.FloatField()
    timestamp = models.DateTimeField(auto_now_add=True)

