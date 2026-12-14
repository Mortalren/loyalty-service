from django.http import JsonResponse
from django.shortcuts import get_object_or_404
import requests
from .models import Cart

FLASK_URL = "http://127.0.0"

def checkout_cart(request, cart_id):
  cart = get_object_or_404(Cart, id=cart_id)
  base_total = cart.get_base_total()

  payload = {
      "customer_id": cart.customer.id,
      "loyalty_level": cart.customer.loyalty_level,
      "total_price": base_total,
  }

  try:
    response = requests.post(FLASK_URL, json=payload, timeout=5)
    response.raise_for_status()

    cart.final_price = response.json()["final_price"]
    cart.save()

    return JsonResponse({
        "status": "Оплачено",
        "customer": cart.customer.name,
        "loyalty_level": cart.customer.loyalty_level,
        "base_price": base_total,
        "final_price": float(cart.final_price),
    })

  except requests.RequestException:
    cart.final_price = base_total
    cart.save()
    return JsonResponse(
        {
            "status": "Сервис скидок недоступен, применена базовая цена",
            "final_price": float(cart.final_price),
        },
        status=503,
    )
