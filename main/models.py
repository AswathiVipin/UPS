from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    phone_number=models.CharField(max_length=10)
    profile_pic=models.ImageField(upload_to='image/',blank=True,null=True)
    dob=models.DateField()


    REQUIRED_FIELDS = ["dob"]



