from django.db import models
from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    full_name = models.CharField("ФИО", max_length=255)
    personal_data_consent = models.BooleanField("Согласие на обработку ПД", default=False)

    def __str__(self):
        return f"{self.full_name} ({self.username})"
