from django.contrib import admin
from .models import Cart, Customer, Product

admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Cart)
