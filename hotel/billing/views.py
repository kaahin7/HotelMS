from decimal import Decimal

from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, redirect, render

from reservations.models import Reservation
from .models import Payment, ServiceCharge


@login_required
def invoice(request, reservation_id):
    reservation = get_object_or_404(Reservation, reservation_id=reservation_id)
    charges = ServiceCharge.objects.filter(reservation=reservation)
    payments = Payment.objects.filter(reservation=reservation)
    subtotal = reservation.room.price + sum(charge.amount for charge in charges)
    paid = sum(payment.amount for payment in payments)
    balance = subtotal - paid
    if request.method == 'POST':
        if 'payment_amount' in request.POST:
            amount = Decimal(request.POST.get('payment_amount', '0'))
            Payment.objects.create(reservation=reservation, amount=amount)
            messages.success(request, 'Payment recorded successfully.')
        elif 'charge_description' in request.POST:
            ServiceCharge.objects.create(
                reservation=reservation,
                description=request.POST.get('charge_description', '').strip(),
                amount=Decimal(request.POST.get('charge_amount', '0')),
                department=request.POST.get('department', 'Restaurant'),
            )
            messages.success(request, 'Service charge added successfully.')
        return redirect('invoice', reservation_id=reservation.reservation_id)
    return render(request, 'billing/invoice.html', {
        'reservation': reservation,
        'payments': payments,
        'charges': charges,
        'subtotal': subtotal,
        'paid': paid,
        'balance': balance,
    })
