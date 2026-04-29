from django.test import TestCase
from restaurant.models import Menu, Booking
from datetime import datetime, timezone
from decimal import Decimal

class MenuModelTest(TestCase):
    def setUp(self):
        self.menu_item = Menu.objects.create(
            title="Greek Salad",
            price=Decimal('12.99'),
            inventory=50,
        )

    def test_menu_str(self):
        """Test Menu __str__ returns correct string"""
        self.assertEqual(str(self.menu_item), "Greek Salad : 12.99")

    def test_menu_fields(self):
        """Test Menu fields are saved correctly"""
        item = Menu.objects.get(title="Greek Salad")
        self.assertEqual(item.price, Decimal('12.99'))
        self.assertEqual(item.inventory, 50)

    def test_menu_title(self):
        """Test Menu title is correct"""
        self.assertEqual(self.menu_item.title, "Greek Salad")


class BookingModelTest(TestCase):
    def setUp(self):
        self.booking = Booking.objects.create(
            name="John Doe",
            no_of_guests=4,
            booking_date=datetime(2024, 12, 25, 18, 0, 0, tzinfo=timezone.utc),
        )

    def test_booking_str(self):
        """Test Booking __str__ contains the name"""
        self.assertIn("John Doe", str(self.booking))

    def test_booking_guests(self):
        """Test booking number of guests is saved correctly"""
        b = Booking.objects.get(name="John Doe")
        self.assertEqual(b.no_of_guests, 4)

    def test_booking_name(self):
        """Test booking name is correct"""
        self.assertEqual(self.booking.name, "John Doe")
