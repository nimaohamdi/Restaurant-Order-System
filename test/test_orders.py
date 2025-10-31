import unittest
from app.controllers.orders_controller import create_order, get_all_orders

class TestOrders(unittest.TestCase):
    def test_create_order(self):
        order = create_order([{'id': 1, 'name': 'Burger', 'price': 5, 'quantity': 2}])
        self.assertEqual(len(get_all_orders()), 1)
        self.assertEqual(order.items[0]['name'], 'Burger')

if __name__ == '__main__':
    unittest.main()
