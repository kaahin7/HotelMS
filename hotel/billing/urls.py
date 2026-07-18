from django.urls import path

from . import views

urlpatterns = [
    path('<int:reservation_id>/', views.invoice, name='invoice'),
]
