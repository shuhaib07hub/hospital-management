from django.db import models
from users.models import Users


class Department(models.Model):
    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name


class AppointmentReport(models.Model):
    title = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
