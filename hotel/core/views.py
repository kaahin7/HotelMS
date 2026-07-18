from django.contrib.auth.decorators import login_required
from django.shortcuts import render

from rooms.models import Room


def home(request):
    rooms = Room.objects.all()[:6]
    return render(request, 'core/home.html', {'rooms': rooms})


@login_required
def dashboard(request):
    return render(request, 'core/dashboard.html')
