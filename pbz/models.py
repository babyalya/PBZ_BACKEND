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

    description = models.TextField(
        blank=True,
        null=True
    )

    branches = models.ManyToManyField(
        Branch,
        related_name="services"
    )

    def __str__(self):
        return self.service_name


from django.contrib.auth.models import AbstractUser


class Customer(AbstractUser):
    email = models.EmailField(unique=True)

    phone = models.CharField(
        max_length=20,
        blank=True
    )

    def __str__(self):
        return self.username
    

class ATM(models.Model):
    atm_name = models.CharField(
        max_length=100
    )

    address = models.CharField(
        max_length=255
    )

    latitude = models.DecimalField(
        max_digits=10,
        decimal_places=8
    )

    longitude = models.DecimalField(
        max_digits=11,
        decimal_places=8
    )

    atm_status = models.BooleanField(
        default=True
    )

    opening_hours = models.CharField(
        max_length=100,
        blank=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return self.atm_name