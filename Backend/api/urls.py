from django.urls import path
from . import views

urlpatterns = [
    # Passenger URLs
    path('passengers/add/', views.add_passenger),
    path('passengers/', views.get_passengers),
    path('passengers/update/<int:id>/', views.update_passenger),
    path('passengers/delete/<int:id>/', views.delete_passenger),
    path('passengers/login/', views.login_passenger),

    # Bus URLs
    path('buses/add/', views.add_bus),
    path('buses/', views.get_buses),
    path('buses/update/<int:id>/', views.update_bus),
    path('buses/delete/<int:id>/', views.delete_bus),

    # Route URLs
    path('routes/add/', views.add_route),
    path('routes/', views.get_routes),
    path('routes/update/<int:id>/', views.update_route),
    path('routes/delete/<int:id>/', views.delete_route),

    # Booking URLs
    path('bookings/add/', views.add_booking),
    path('bookings/', views.get_bookings),
    path('bookings/update/<int:id>/', views.update_booking),
    path('bookings/delete/<int:id>/', views.delete_booking),

    # Payment URLs
    path('payments/add/', views.add_payment),
    path('payments/', views.get_payments),
    path('payments/update/<int:id>/', views.update_payment),
    path('payments/delete/<int:id>/', views.delete_payment),
]
