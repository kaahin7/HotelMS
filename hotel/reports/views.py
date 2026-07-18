import json
from datetime import datetime

from django.contrib.auth.decorators import login_required
from django.db.models import Count, Sum
from django.shortcuts import render

from billing.models import Payment
from reservations.models import Reservation
from rooms.models import Room


@login_required
def reports_page(request):
    occupancy_labels = []
    occupancy_values = []
    revenue_labels = []
    revenue_values = []
    room_status_labels = []
    room_status_values = []
    room_count = Room.objects.count() or 1
    for offset in range(5, -1, -1):
        month = datetime.now().month - offset
        year = datetime.now().year
        while month <= 0:
            month += 12
            year -= 1
        label = datetime(year, month, 1).strftime('%b %Y')
        occupancy_labels.append(label)
        reservations = Reservation.objects.filter(check_in_date__year=year, check_in_date__month=month)
        occupancy_values.append(round((reservations.count() / room_count) * 100))
        revenue = Payment.objects.filter(payment_date__year=year, payment_date__month=month).aggregate(total=Sum('amount'))['total'] or 0
        revenue_labels.append(label)
        revenue_values.append(float(revenue))
    status_counts = Room.objects.values('status').annotate(count=Count('room_id'))
    room_status_labels = [entry['status'] for entry in status_counts]
    room_status_values = [entry['count'] for entry in status_counts]
    return render(request, 'reports/index.html', {
        'occupancy_labels': json.dumps(occupancy_labels),
        'occupancy_values': json.dumps(occupancy_values),
        'revenue_labels': json.dumps(revenue_labels),
        'revenue_values': json.dumps(revenue_values),
        'room_status_labels': json.dumps(room_status_labels),
        'room_status_values': json.dumps(room_status_values),
    })
