from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models

class User(AbstractUser):
    is_recruiter = models.BooleanField(default=False)
    is_seeker = models.BooleanField(default=False)
