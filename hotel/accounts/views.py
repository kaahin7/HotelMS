from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import get_object_or_404, redirect, render

from .models import StaffProfile


def _is_admin(user):
    return user.is_authenticated and getattr(getattr(user, 'staff_profile', None), 'position', None) == 'Admin'


@login_required
def staff_management(request):
    if not _is_admin(request.user):
        messages.error(request, 'Only admins can manage staff.')
        return redirect('dashboard')
    users = User.objects.select_related('staff_profile').all().order_by('username')
    return render(request, 'accounts/staff.html', {'users': users})


@login_required
def staff_create(request):
    if not _is_admin(request.user):
        messages.error(request, 'Only admins can manage staff.')
        return redirect('dashboard')
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')
        user = User.objects.create_user(username=username, email=email, password=password)
        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name = request.POST.get('last_name', '').strip()
        user.save()
        StaffProfile.objects.create(
            user=user,
            position=request.POST.get('position', 'Receptionist'),
            phone=request.POST.get('phone', '').strip(),
        )
        messages.success(request, 'Staff member created successfully.')
        return redirect('staff_management')
    return render(request, 'accounts/staff_form.html', {'form_mode': 'create'})


@login_required
def staff_update(request, user_id):
    if not _is_admin(request.user):
        messages.error(request, 'Only admins can manage staff.')
        return redirect('dashboard')
    user = get_object_or_404(User, pk=user_id)
    profile = getattr(user, 'staff_profile', None)
    if request.method == 'POST':
        user.username = request.POST.get('username', user.username).strip()
        user.email = request.POST.get('email', '').strip()
        user.first_name = request.POST.get('first_name', '').strip()
        user.last_name = request.POST.get('last_name', '').strip()
        user.save()
        if profile is None:
            profile = StaffProfile.objects.create(user=user)
        profile.position = request.POST.get('position', 'Receptionist')
        profile.phone = request.POST.get('phone', '').strip()
        profile.save()
        messages.success(request, 'Staff member updated successfully.')
        return redirect('staff_management')
    return render(request, 'accounts/staff_form.html', {'form_mode': 'edit', 'user_obj': user, 'profile': profile})


@login_required
def staff_delete(request, user_id):
    if not _is_admin(request.user):
        messages.error(request, 'Only admins can manage staff.')
        return redirect('dashboard')
    user = get_object_or_404(User, pk=user_id)
    if request.method == 'POST' and user != request.user:
        user.delete()
        messages.success(request, 'Staff member deleted successfully.')
    return redirect('staff_management')
