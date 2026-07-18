import json

from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from django.shortcuts import get_object_or_404, render
from django.views.decorators.http import require_POST

from .models import Room


def room_gallery(request):
    room_type = request.GET.get('room_type')
    max_price = request.GET.get('max_price')
    rooms = Room.objects.all()
    if room_type:
        rooms = rooms.filter(room_type=room_type)
    if max_price:
        rooms = rooms.filter(price__lte=max_price)
    return render(request, 'rooms/gallery.html', {'rooms': rooms, 'room_type': room_type, 'max_price': max_price})


@login_required
def room_board(request):
    rooms = Room.objects.all().order_by('room_number')
    return render(request, 'rooms/board.html', {'rooms': rooms})


@login_required
@require_POST
def update_status(request):
    payload = json.loads(request.body.decode('utf-8'))
    room = get_object_or_404(Room, room_id=payload.get('room_id'))
    room.status = payload.get('status', room.status)
    room.save(update_fields=['status'])
    return JsonResponse({'ok': True, 'status': room.status})
