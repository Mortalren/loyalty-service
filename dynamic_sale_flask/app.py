from abc import ABC, abstractmethod
from flask import Flask, jsonify, request

app = Flask(__name__)


class BaseCustomer(ABC):

  def __init__(self, total_price):
    self.total_price = float(total_price)

  @abstractmethod
  def apply_discount(self):
    pass


class StandardCustomer(BaseCustomer):

  def apply_discount(self):
    return round(self.total_price, 2)


class SilverCustomer(BaseCustomer):

  def apply_discount(self):
    return round(self.total_price * 0.95, 2)


class GoldCustomer(BaseCustomer):

  def apply_discount(self):
    return round(max(0.0, (self.total_price * 0.90) - 500.0), 2)


CUSTOMER_CLASSES = {
    "Standard": StandardCustomer,
    "Silver": SilverCustomer,
    "Gold": GoldCustomer,
}


@app.route("/api/calculate-discount", methods=["POST"])
def calculate_discount():
  data = request.get_json()
  level = data.get("loyalty_level", "Standard")
  total_price = data.get("total_price", 0)

  customer_class = CUSTOMER_CLASSES.get(level, StandardCustomer)
  customer = customer_class(total_price)
  final_price = customer.apply_discount()

  return jsonify({"final_price": final_price})


if __name__ == "__main__":
  app.run(port=5001, debug=True)