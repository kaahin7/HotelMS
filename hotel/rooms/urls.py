from django.urls import path

from . import views

urlpatterns = [
    path('', views.room_gallery, name='room_gallery'),
    path('board/', views.room_board, name='room_board'),
    path('board/update-status/', views.update_status, name='update_room_status'),
]
