from django.urls import path
from . import views

urlpatterns = [
    path('search/', views.search_buses, name='search_buses'),
    path('book/<int:bus_id>/', views.book_seat, name='book_seat'),
    path('history/', views.booking_history, name='booking_history'),
    path('cancel/<int:booking_id>/', views.cancel_booking, name='cancel_booking'),
    path('feedback/', views.submit_feedback, name='submit_feedback'),
    path('feedback/thank-you/', views.feedback_thank_you, name='feedback_thank_you'),
    path('make-payment/<int:booking_id>/', views.make_payment, name='make_payment'),
]
