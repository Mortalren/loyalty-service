from django.contrib import admin
from django.shortcuts import redirect
from django.urls import path
from orders.views import checkout_cart

urlpatterns = [
    path('', lambda request: redirect('admin/')),
    path('admin/', admin.site.urls),
    path('checkout/<int:cart_id>/', checkout_cart),
]