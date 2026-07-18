from django.urls import path

from . import views

urlpatterns = [
    path('', views.reservation_list, name='reservation_list'),
    path('new/', views.reservation_create, name='reservation_create'),
    path('<int:pk>/edit/', views.reservation_update, name='reservation_update'),
    path('<int:pk>/delete/', views.reservation_delete, name='reservation_delete'),
    path('<int:pk>/checkin/', views.check_in, name='check_in'),
    path('<int:pk>/checkout/', views.check_out, name='check_out'),
]
