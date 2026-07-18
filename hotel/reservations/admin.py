from django.contrib import admin

from .models import Reservation


@admin.register(Reservation)
class ReservationAdmin(admin.ModelAdmin):
    list_display = ('reservation_id', 'customer', 'room', 'check_in_date', 'check_out_date', 'status')
    search_fields = ('customer__full_name', 'room__room_number')
    list_filter = ('status', 'check_in_date')
