from django.db import models
from django.contrib.auth.models import User

class Company(models.Model):
    name = models.CharField(max_length=100)
    country = models.CharField(max_length=100)
    owner = models.ForeignKey(User, on_delete=models.CASCADE,
                              related_name="cars")

    def __str__(self):
        return self.name


class Car(models.Model):
    name = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name='cars')

    def __str__(self):
        return f"{self.name} ({self.model}, {self.year})"
