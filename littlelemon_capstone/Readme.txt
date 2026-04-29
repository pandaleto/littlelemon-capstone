===========================================================
  Little Lemon Restaurant - Back-End Developer Capstone
===========================================================

SETUP INSTRUCTIONS
------------------
1. Clone the repository:
   git clone <repo-url>
   cd littlelemon_capstone

2. Create & activate virtual environment:
   pipenv shell

3. Install dependencies:
   pipenv install

4. Configure MySQL database:
   - Create database: CREATE DATABASE littlelemon;
   - Update settings.py with your MySQL credentials (USER, PASSWORD)

5. Run migrations:
   python manage.py makemigrations
   python manage.py migrate

6. Create superuser:
   python manage.py createsuperuser

7. Run the server:
   python manage.py runserver

8. Run tests:
   USE_SQLITE=1 python manage.py test restaurant.tests

===========================================================
  API PATHS TO TEST (with Insomnia or Postman)
===========================================================

BASE URL: http://127.0.0.1:8000

--- USER REGISTRATION & AUTHENTICATION ---

POST   /auth/users/
       Register a new user
       Body: { "username": "user1", "password": "pass", "email": "user1@email.com" }

POST   /auth/token/login/
       Obtain authentication token
       Body: { "username": "user1", "password": "pass" }
       Returns: { "auth_token": "your-token-here" }

POST   /auth/token/logout/
       Logout (invalidate token)
       Header: Authorization: Token <your-token>

GET    /restaurant/users/me/
       Get current authenticated user
       Header: Authorization: Token <your-token>

--- MENU API ---

GET    /restaurant/menu/
       List all menu items
       Header: Authorization: Token <your-token>

POST   /restaurant/menu/
       Create a new menu item
       Header: Authorization: Token <your-token>
       Body: { "title": "Greek Salad", "price": "12.99", "inventory": 50 }

GET    /restaurant/menu/<id>/
       Get single menu item
       Header: Authorization: Token <your-token>

PUT    /restaurant/menu/<id>/
       Update a menu item (full update)
       Header: Authorization: Token <your-token>
       Body: { "title": "Greek Salad", "price": "13.99", "inventory": 45 }

PATCH  /restaurant/menu/<id>/
       Partially update a menu item
       Header: Authorization: Token <your-token>
       Body: { "price": "14.99" }

DELETE /restaurant/menu/<id>/
       Delete a menu item
       Header: Authorization: Token <your-token>

--- TABLE BOOKING API ---

GET    /restaurant/booking/
       List all bookings
       Header: Authorization: Token <your-token>

POST   /restaurant/booking/
       Create a new booking
       Header: Authorization: Token <your-token>
       Body: { "name": "John Doe", "no_of_guests": 4, "booking_date": "2024-12-25T19:00:00Z" }

GET    /restaurant/booking/<id>/
       Get single booking
       Header: Authorization: Token <your-token>

PUT    /restaurant/booking/<id>/
       Update a booking (full update)
       Header: Authorization: Token <your-token>
       Body: { "name": "Jane Doe", "no_of_guests": 2, "booking_date": "2024-12-26T18:00:00Z" }

PATCH  /restaurant/booking/<id>/
       Partially update a booking
       Header: Authorization: Token <your-token>
       Body: { "no_of_guests": 6 }

DELETE /restaurant/booking/<id>/
       Delete a booking
       Header: Authorization: Token <your-token>

--- STATIC HTML ---

GET    /restaurant/
       Little Lemon homepage (serves static HTML)

--- ADMIN ---

GET    /admin/
       Django admin panel (login with superuser credentials)

===========================================================
  NOTES
===========================================================
- All API endpoints require Token authentication
- Include header: Authorization: Token <your-token>
- Get token via POST /auth/token/login/
- MySQL database name: littlelemon
- Default MySQL user: root (update in settings.py if different)
