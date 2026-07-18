from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.shortcuts import get_object_or_404, redirect, render

from customers.models import Customer
from rooms.models import Room
from .models import Reservation


@login_required
def reservation_list(request):
    q = request.GET.get('q', '').strip()
    queryset = Reservation.objects.select_related('customer', 'room').all().order_by('-reservation_id')
    if q:
        queryset = queryset.filter(Q(customer__full_name__icontains=q) | Q(room__room_number__icontains=q))
    paginator = Paginator(queryset, 20)
    page_obj = paginator.get_page(request.GET.get('page'))
    return render(request, 'reservations/list.html', {'page_obj': page_obj, 'q': q})


@login_required
def reservation_create(request):
    customers = Customer.objects.all()
    rooms = Room.objects.all()
    if request.method == 'POST':
        reservation = Reservation(
            check_in_date=request.POST.get('check_in_date'),
            check_out_date=request.POST.get('check_out_date'),
            customer_id=request.POST.get('customer'),
            room_id=request.POST.get('room'),
            status=request.POST.get('status', 'Booked'),
        )
        reservation.customer = Customer.objects.get(pk=request.POST.get('customer')) if request.POST.get('customer') else None
        reservation.room = Room.objects.get(pk=request.POST.get('room')) if request.POST.get('room') else None
        try:
            reservation.full_clean()
        except Exception as exc:
            messages.error(request, str(exc))
            return render(request, 'reservations/form.html', {'reservation': reservation, 'customers': customers, 'rooms': rooms})
        reservation.save()
        messages.success(request, 'Reservation created successfully.')
        return redirect('reservation_list')
    return render(request, 'reservations/form.html', {'reservation': None, 'customers': customers, 'rooms': rooms})


@login_required
def reservation_update(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    customers = Customer.objects.all()
    rooms = Room.objects.all()
    if request.method == 'POST':
        reservation.check_in_date = request.POST.get('check_in_date')
        reservation.check_out_date = request.POST.get('check_out_date')
        reservation.customer_id = request.POST.get('customer')
        reservation.room_id = request.POST.get('room')
        reservation.status = request.POST.get('status', reservation.status)
        reservation.customer = Customer.objects.get(pk=request.POST.get('customer')) if request.POST.get('customer') else None
        reservation.room = Room.objects.get(pk=request.POST.get('room')) if request.POST.get('room') else None
        try:
            reservation.full_clean()
        except Exception as exc:
            messages.error(request, str(exc))
            return render(request, 'reservations/form.html', {'reservation': reservation, 'customers': customers, 'rooms': rooms})
        reservation.save()
        messages.success(request, 'Reservation updated successfully.')
        return redirect('reservation_list')
    return render(request, 'reservations/form.html', {'reservation': reservation, 'customers': customers, 'rooms': rooms})


@login_required
def reservation_delete(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    if request.method == 'POST':
        reservation.delete()
        messages.success(request, 'Reservation deleted successfully.')
    return redirect('reservation_list')


@login_required
def check_in(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = 'Checked-in'
    reservation.room.status = 'Occupied'
    reservation.room.save(update_fields=['status'])
    reservation.save(update_fields=['status'])
    messages.success(request, 'Check in guest')
    return redirect('reservation_list')


@login_required
def check_out(request, pk):
    reservation = get_object_or_404(Reservation, pk=pk)
    reservation.status = 'Checked-out'
    reservation.room.status = 'Clean'
    reservation.room.save(update_fields=['status'])
    reservation.save(update_fields=['status'])
    messages.success(request, 'Check out guest')
    return redirect('reservation_list')
