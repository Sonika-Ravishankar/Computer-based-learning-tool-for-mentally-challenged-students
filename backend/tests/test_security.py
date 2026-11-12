
import unittest

from app.utils.security import hash_password, verify_password


class TestPasswordSecurity(unittest.TestCase):

    def test_password_hashing(self):
        password = "Test@123"

        hashed_password = hash_password(password)

        # Hash should not equal original password
        self.assertNotEqual(password, hashed_password)

        # Correct password should verify
        self.assertTrue(
            verify_password(hashed_password, password)
        )

        # Incorrect password should fail
        self.assertFalse(
            verify_password(hashed_password, "Wrong@123")
        )


if __name__ == "__main__":
    unittest.main()
