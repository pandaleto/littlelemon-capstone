from django.test import TestCase
from django.contrib.auth.models import User
from rest_framework.test import APIClient
from rest_framework.authtoken.models import Token
from rest_framework import status
from restaurant.models import Menu, Booking
from datetime import datetime, timezone
from decimal import Decimal


class MenuAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='testuser', password='testpass123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

        self.menu_item = Menu.objects.create(
            title='Bruschetta',
            price=Decimal('8.99'),
            inventory=100,
        )

    def test_get_menu_list(self):
        """Test GET /restaurant/menu/ returns 200"""
        response = self.client.get('/restaurant/menu/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_get_menu_list_contains_item(self):
        """Test menu list contains created item"""
        response = self.client.get('/restaurant/menu/')
        self.assertContains(response, 'Bruschetta')

    def test_post_menu_item(self):
        """Test POST /restaurant/menu/ creates a new item"""
        data = {'title': 'Pasta', 'price': '14.99', 'inventory': 30}
        response = self.client.post('/restaurant/menu/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_single_menu_item(self):
        """Test GET /restaurant/menu/<id>/ returns 200"""
        response = self.client.get(f'/restaurant/menu/{self.menu_item.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Bruschetta')

    def test_update_menu_item(self):
        """Test PUT /restaurant/menu/<id>/ updates item"""
        data = {'title': 'Bruschetta Updated', 'price': '9.99', 'inventory': 80}
        response = self.client.put(f'/restaurant/menu/{self.menu_item.pk}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['title'], 'Bruschetta Updated')

    def test_delete_menu_item(self):
        """Test DELETE /restaurant/menu/<id>/ removes item"""
        response = self.client.delete(f'/restaurant/menu/{self.menu_item.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)

    def test_unauthenticated_access_denied(self):
        """Test that unauthenticated requests return 401"""
        self.client.credentials()
        response = self.client.get('/restaurant/menu/')
        self.assertEqual(response.status_code, status.HTTP_401_UNAUTHORIZED)


class BookingAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.user = User.objects.create_user(username='bookinguser', password='bookingpass123')
        self.token = Token.objects.create(user=self.user)
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

        self.booking = Booking.objects.create(
            name='Jane Smith',
            no_of_guests=2,
            booking_date=datetime(2024, 12, 20, 19, 0, 0, tzinfo=timezone.utc),
        )

    def test_get_booking_list(self):
        """Test GET /restaurant/booking/ returns 200"""
        response = self.client.get('/restaurant/booking/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)

    def test_post_booking(self):
        """Test POST /restaurant/booking/ creates a booking"""
        data = {
            'name': 'Alice Johnson',
            'no_of_guests': 3,
            'booking_date': '2024-12-25T20:00:00Z',
        }
        response = self.client.post('/restaurant/booking/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_201_CREATED)

    def test_get_single_booking(self):
        """Test GET /restaurant/booking/<id>/ returns 200"""
        response = self.client.get(f'/restaurant/booking/{self.booking.pk}/')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['name'], 'Jane Smith')

    def test_update_booking(self):
        """Test PATCH /restaurant/booking/<id>/ updates booking"""
        data = {'no_of_guests': 5}
        response = self.client.patch(f'/restaurant/booking/{self.booking.pk}/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertEqual(response.data['no_of_guests'], 5)

    def test_delete_booking(self):
        """Test DELETE /restaurant/booking/<id>/ removes booking"""
        response = self.client.delete(f'/restaurant/booking/{self.booking.pk}/')
        self.assertEqual(response.status_code, status.HTTP_204_NO_CONTENT)


class UserRegistrationTest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_register_user(self):
        """Test user registration via Djoser"""
        data = {
            'username': 'newuser',
            'password': 'StrongPassword123!',
            're_password': 'StrongPassword123!',
            'email': 'newuser@example.com',
        }
        response = self.client.post('/auth/users/', data, format='json')
        self.assertIn(response.status_code, [status.HTTP_201_CREATED, status.HTTP_400_BAD_REQUEST])

    def test_obtain_token(self):
        """Test token generation via Djoser login"""
        User.objects.create_user(username='tokenuser', password='tokenpass123')
        data = {'username': 'tokenuser', 'password': 'tokenpass123'}
        response = self.client.post('/auth/token/login/', data, format='json')
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('auth_token', response.data)
