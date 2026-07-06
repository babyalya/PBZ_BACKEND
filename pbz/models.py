from django.contrib.auth.models import AbstractUser
from django.db import models

# Create your models here.

class Category(models.Model):
    category_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.category_name
    

class Branch(models.Model):
    branch_name = models.CharField(max_length=100)
    address = models.CharField(max_length=255)
    latitude = models.DecimalField(max_digits=10, decimal_places=8)
    longitude = models.DecimalField(max_digits=11, decimal_places=8)
    phone = models.CharField(max_length=20)
    opening_hours = models.CharField(max_length=100)
    atm_status = models.BooleanField(default=True)

    category = models.ForeignKey(
        Category,
        on_delete=models.CASCADE,
        related_name='branches'
    )

    def __str__(self):
        return self.branch_name


class Service(models.Model):
    service_name = models.CharField(max_length=100)
    description = models.TextField(blank=True, null=True)

    branch = models.ForeignKey(
        Branch,
        on_delete=models.CASCADE,
        related_name='services'
    )

    def __str__(self):
        return self.service_name




from django.contrib.auth.models import AbstractUser
from django.db import models


class Customer(AbstractUser):
    

    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=20)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['first_name', 'last_name', 'phone']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"