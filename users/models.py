from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    email = models.EmailField(unique=True)
    unit_size = models.CharField(max_length=50, blank=True)
    risk_style = models.CharField(max_length=50, blank=True)
    notification_settings = models.JSONField(default=dict, blank=True)
    preferred_sports = models.JSONField(default=list, blank=True)
