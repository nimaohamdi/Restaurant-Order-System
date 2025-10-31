import unittest
from app.controllers.users_controller import create_user, get_all_users

class TestUsers(unittest.TestCase):
    def test_create_user(self):
        user = create_user("John", "john@example.com")
        self.assertEqual(len(get_all_users()), 1)
        self.assertEqual(user.name, "John")

if __name__ == '__main__':
    unittest.main()
