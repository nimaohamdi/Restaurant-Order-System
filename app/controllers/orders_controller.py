from app.models.order import Order
from app.models.item import Item

orders = []

def create_order(items):
    order = Order(items)
    orders.append(order)
    return order

def get_all_orders():
    return orders

def get_order_by_id(order_id):
    for order in orders:
        if order.id == order_id:
            return order
    return None
