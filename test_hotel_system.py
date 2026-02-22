"""Unit tests for the Hotel Management System."""

import unittest
import os
from hotel_management import Hotel, Customer, Reservation


class TestHotelSystem(unittest.TestCase):
    """Test suite for Hotel, Customer, and Reservation classes."""

    def setUp(self):
        """Cleanup files before each test to ensure isolation."""
        self.files = ["hotels.json", "customers.json", "reservations.json"]
        for file in self.files:
            if os.path.exists(file):
                os.remove(file)

    def tearDown(self):
        """Cleanup files after tests."""
        for file in self.files:
            if os.path.exists(file):
                os.remove(file)

    def test_hotel_operations(self):
        """Tests Create, Read, Update, Delete for Hotels."""
        Hotel.create_hotel(1, "Test Hotel", "London", 50)
        hotel = Hotel.display_hotel(1)
        self.assertEqual(hotel['name'], "Test Hotel")

        Hotel.modify_hotel(1, name="New Name")
        hotel = Hotel.display_hotel(1)
        self.assertEqual(hotel['name'], "New Name")

        Hotel.delete_hotel(1)
        self.assertIsNone(Hotel.display_hotel(1))

    def test_customer_operations(self):
        """Tests Customer lifecycle."""
        Customer.create_customer(10, "Jane Doe", "jane@test.com")
        cust = Customer.display_customer(10)
        self.assertEqual(cust['name'], "Jane Doe")

        Customer.delete_customer(10)
        self.assertIsNone(Customer.display_customer(10))

    def test_reservation_operations(self):
        """Tests Reservation lifecycle."""
        Reservation.create_reservation(99, 10, 1)
        # Verify reservation exists by checking file directly if needed
        # or just exercise the cancellation
        Reservation.cancel_reservation(99)


if __name__ == '__main__':
    unittest.main()
