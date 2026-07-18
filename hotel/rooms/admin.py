from django.contrib import admin

from .models import Room


@admin.register(Room)
class RoomAdmin(admin.ModelAdmin):
    list_display = ('room_number', 'room_type', 'price', 'status')
    search_fields = ('room_number', 'room_type')
    list_filter = ('room_type', 'status')
