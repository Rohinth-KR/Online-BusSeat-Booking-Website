from django.shortcuts import render
from .models import Bus

def search_buses(request):
    buses = None
    if request.method == "POST":
        source = request.POST.get('source')
        destination = request.POST.get('destination')
        travel_date = request.POST.get('travel_date')

        buses = Bus.objects.filter(
            source__iexact=source,
            destination__iexact=destination,
            travel_date=travel_date
        )

    return render(request, 'search.html', {'buses': buses})

from .models import Booking
from django.contrib.auth.decorators import login_required

@login_required
def book_seat(request, bus_id):
    bus = Bus.objects.get(id=bus_id)
    booked_seats = Booking.objects.filter(bus=bus).values_list('seat_number', flat=True)

    if request.method == "POST":
        selected_seat = request.POST.get('seat')
        if selected_seat in booked_seats:
            return render(request, 'book_seat.html', {'bus': bus, 'booked_seats': booked_seats, 'error': 'Seat already booked'})
        
        Booking.objects.create(
            user=request.user,
            bus=bus,
            seat_number=selected_seat
        )
        return render(request, 'ticket_success.html', {'seat': selected_seat, 'bus': bus})

    return render(request, 'book_seat.html', {'bus': bus, 'booked_seats': booked_seats})
from django.contrib.auth.decorators import login_required

@login_required
def booking_history(request):
    user_bookings = Booking.objects.filter(user=request.user).order_by('-booked_at')
    return render(request, 'bookings/booking_history.html', {'bookings': user_bookings})

from django.shortcuts import redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Booking

@login_required
def cancel_booking(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id, user=request.user)
    booking.delete()
    return redirect('booking_history')

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Feedback

@login_required
def submit_feedback(request):
    if request.method == 'POST':
        rating = request.POST['rating']
        comments = request.POST.get('comments', '')
        Feedback.objects.create(
            user=request.user,
            rating=rating,
            comments=comments
        )
        return redirect('feedback_thank_you')
    return render(request, 'bookings/feedback_form.html')

def feedback_thank_you(request):
    return render(request, 'bookings/feedback_thank_you.html')

from django.shortcuts import render, get_object_or_404, redirect
from .models import Booking

def make_payment(request, booking_id):
    booking = get_object_or_404(Booking, id=booking_id)

    # Simulate a payment (we'll integrate real payment later)
    booking.is_paid = True
    booking.save()

    return render(request, 'bookings/payment_success.html', {'booking': booking})
