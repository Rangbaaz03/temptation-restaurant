from django.shortcuts import render, redirect
from django.contrib import messages
from .forms import ReservationForm

def reservation_view(request):
    if request.method == 'POST':
        form = ReservationForm(request.POST)
        if form.is_valid():
            reservation = form.save(commit=False)
            if request.user.is_authenticated:
                reservation.user = request.user
            reservation.save()
            messages.success(request, "Your Table Reservation Request Has Been Submitted Successfully. We will confirm your booking shortly!")
            return redirect('reservation')
        else:
            messages.error(request, "Please check the reservation details and try again.")
    else:
        initial_data = {}
        if request.user.is_authenticated:
            initial_data = {
                'name': f"{request.user.first_name} {request.user.last_name}".strip() or request.user.username,
                'email': request.user.email,
            }
        form = ReservationForm(initial=initial_data)

    user_reservations = []
    if request.user.is_authenticated:
        from .models import Reservation
        user_reservations = Reservation.objects.filter(user=request.user).order_by('-reservation_date', '-reservation_time')[:5]

    return render(request, 'reservations/reservation.html', {'form': form, 'user_reservations': user_reservations})
