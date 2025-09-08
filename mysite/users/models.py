from django.db import models
from django.contrib.auth.models import User

# Create your models here.
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    picture = models.ImageField(default="profilepic.jpg", upload_to="upload-pictures")

    def __str__(self):
        return self.user.username



class Appointment(models.Model):
    owner_name = models.ForeignKey(User, on_delete=models.CASCADE)
    pet_type = models.CharField(max_length=300)
    pet_name = models.CharField(max_length=200)
    address = models.TextField()
    appointment_date = models.DateTimeField()
    STATUS_CHOICES = [
        ("pending", "Pending"),
        ("confirmed", "Confirmed"),
        ("completed", "Completed"),
        ("cancelled", "Cancelled"),
    ]
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="pending")

    # def __str__(self):
    #     return self.owner_name