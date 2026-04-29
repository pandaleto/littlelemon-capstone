from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import views

router = DefaultRouter()
router.register(r'booking', views.BookingViewSet, basename='booking')

urlpatterns = [
    # Static HTML
    path('', views.index, name='index'),

    # Menu API
    path('menu/', views.MenuItemsView.as_view(), name='menu-list'),
    path('menu/<int:pk>/', views.SingleMenuItemView.as_view(), name='menu-detail'),

    # Booking API (via router: GET/POST /restaurant/booking/, GET/PUT/PATCH/DELETE /restaurant/booking/<id>/)
    path('', include(router.urls)),

    # Current user
    path('users/me/', views.current_user, name='current-user'),
]
