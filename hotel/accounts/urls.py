from django.contrib.auth import views as auth_views
from django.urls import path

from . import views

urlpatterns = [
    path('login/', auth_views.LoginView.as_view(template_name='accounts/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(next_page='home'), name='logout'),
    path('staff/', views.staff_management, name='staff_management'),
    path('staff/new/', views.staff_create, name='staff_create'),
    path('staff/<int:user_id>/edit/', views.staff_update, name='staff_update'),
    path('staff/<int:user_id>/delete/', views.staff_delete, name='staff_delete'),
]
