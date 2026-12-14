from django.db import models

class Product(models.Model):
  name = models.CharField(max_length=200)
  price = models.DecimalField(max_digits=10, decimal_places=2)

  def __str__(self):
    return self.name

class Customer(models.Model):
  LOYALTY_CHOICES = [
      ("Standard", "Standard"),
      ("Silver", "Silver"),
      ("Gold", "Gold"),
  ]
  name = models.CharField(max_length=150)
  loyalty_level = models.CharField(
      max_length=20, choices=LOYALTY_CHOICES, default="Standard"
  )

  def __str__(self):
    return f"{self.name} ({self.loyalty_level})"

class Cart(models.Model):
  customer = models.ForeignKey(Customer, on_delete=models.CASCADE)
  products = models.ManyToManyField(Product)
  final_price = models.DecimalField(
      max_digits=10, decimal_places=2, null=True, blank=True
  )

  def get_base_total(self):
    return float(sum(p.price for p in self.products.all()))
