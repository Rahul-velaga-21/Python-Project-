from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    age = models.IntegerField()
    height = models.FloatField()
    weight = models.FloatField()

    def __str__(self):
        return self.user.username


class Workout(models.Model):
    BODY_PART_CHOICES = [
        ('abs', 'Abs'),
        ('arms', 'Arms'),
        ('chest', 'Chest'),
        ('legs', 'Legs'),
        ('back', 'Back'),
        ('shoulders', 'Shoulders'),
    ]

    name = models.CharField(max_length=100)
    body_part = models.CharField(max_length=20, choices=BODY_PART_CHOICES)
    sets = models.IntegerField(default=3)
    timer = models.IntegerField(default=30)

    def __str__(self):
        return self.name