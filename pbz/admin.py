from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import Customer
from .models import Category, Branch, Service, Customer

# Register your models here.
admin.site.register(Category)
admin.site.register(Branch)
admin.site.register(Service)
admin.site.register(Customer)